//! The third-party licence list: `THIRD-PARTY-LICENSES.md` at the repo root, shipped in the
//! release tarball and shown in About. It lists every crate linked into the `sought` binary
//! for `x86_64` Linux, with its licence and the licence texts the crate ships.
//!
//! Only normal dependencies are walked. Build and dev dependencies and proc-macro crates run
//! at compile time and aren't part of the binary we distribute.

use std::collections::{BTreeMap, HashMap, HashSet};
use std::fmt::Write as _;
use std::path::{Path, PathBuf};
use std::process::Command;

use serde_json::Value;

use crate::TaskError;

/// The file this task writes, relative to the workspace root.
const OUTPUT_FILE: &str = "THIRD-PARTY-LICENSES.md";

/// The package whose shipped dependency tree is listed.
const BINARY_PACKAGE: &str = "sought";

/// The only target Sought ships for, so platform-specific crates for others are left out.
const TARGET: &str = "x86_64-unknown-linux-gnu";

/// The most packages the walk visits. The GPUI tree is several hundred; far more means the
/// metadata isn't what we expect.
const PACKAGES_MAX: usize = 4_096;

/// The most licence files read from one crate.
const LICENCE_FILES_PER_CRATE_MAX: usize = 16;

/// The largest licence file read, in bytes. Real ones are under 30 KiB.
const LICENCE_FILE_BYTES_MAX: u64 = 512 * 1024;

const _: () = assert!(LICENCE_FILES_PER_CRATE_MAX > 0);
const _: () = assert!(PACKAGES_MAX > LICENCE_FILES_PER_CRATE_MAX);

/// What [`run`] does with the list it generates.
#[derive(Clone, Copy)]
pub enum Mode {
    /// Write it to [`OUTPUT_FILE`].
    Write,
    /// Compare it with the committed [`OUTPUT_FILE`] and fail if they differ.
    Check,
}

/// One crate linked into the binary.
struct Shipped {
    /// `name version`, as it appears in the list.
    label: String,
    /// The SPDX licence expression, or the `license-file` path when that's all it declares.
    licence: String,
    /// The licence and notice texts found in the crate's directory, by file name.
    texts: Vec<String>,
}

/// Generates the list from `cargo metadata` and writes or checks it.
///
/// # Errors
///
/// [`TaskError::CommandFailed`] if `cargo metadata` fails, [`TaskError::MetadataInvalid`]
/// if its output is malformed, [`TaskError::Io`] if a file can't be read or written, and
/// [`TaskError::LicencesOutdated`] in [`Mode::Check`] when the committed file differs.
pub fn run(root: &Path, mode: Mode) -> Result<(), TaskError> {
    let metadata = cargo_metadata(root)?;
    let shipped = shipped_crates(&metadata)?;
    assert!(!shipped.is_empty(), "the binary links at least GPUI");
    let list = render(&shipped);

    let path = root.join(OUTPUT_FILE);
    match mode {
        Mode::Write => {
            std::fs::write(&path, &list).map_err(|error| TaskError::Io { path, error })?;
            eprintln!("xtask: wrote {OUTPUT_FILE} with {} crates", shipped.len());
            Ok(())
        }
        Mode::Check => {
            let committed = std::fs::read_to_string(&path).map_err(|error| TaskError::Io {
                path: path.clone(),
                error,
            })?;
            if committed == list {
                Ok(())
            } else {
                Err(TaskError::LicencesOutdated)
            }
        }
    }
}

/// Runs `cargo metadata` for the shipped target and parses its JSON.
fn cargo_metadata(root: &Path) -> Result<Value, TaskError> {
    let mut command = Command::new(crate::cargo());
    command
        .args([
            "metadata",
            "--format-version",
            "1",
            "--locked",
            "--filter-platform",
            TARGET,
        ])
        .current_dir(root);
    let line = crate::command_line(&command);
    let output = match command.output() {
        Ok(output) => output,
        Err(error) => return Err(TaskError::CommandNotStarted { line, error }),
    };
    if !output.status.success() {
        return Err(TaskError::CommandFailed {
            line,
            status: output.status.to_string(),
        });
    }
    let metadata: Value = serde_json::from_slice(&output.stdout)
        .map_err(|_| TaskError::MetadataInvalid { reason: "not JSON" })?;
    assert!(metadata.is_object());
    Ok(metadata)
}

/// Walks the resolved graph from the binary package and returns every crate it ships,
/// sorted by name then version, workspace members excluded.
fn shipped_crates(metadata: &Value) -> Result<Vec<Shipped>, TaskError> {
    let packages = index_by_id(metadata, "packages")?;
    let nodes = index_by_id(&metadata["resolve"], "nodes")?;
    let members = string_set(&metadata["workspace_members"], "workspace_members")?;
    let root_id = members
        .iter()
        .copied()
        .find(|id| {
            packages
                .get(id)
                .is_some_and(|package| package["name"] == BINARY_PACKAGE)
        })
        .ok_or(TaskError::MetadataInvalid {
            reason: "no `sought` workspace member",
        })?;

    let mut visited: HashSet<&str> = HashSet::with_capacity(PACKAGES_MAX);
    let mut queue: Vec<&str> = Vec::with_capacity(PACKAGES_MAX);
    queue.push(root_id);
    visited.insert(root_id);
    while let Some(id) = queue.pop() {
        assert!(
            visited.len() <= PACKAGES_MAX,
            "dependency tree is unexpectedly large"
        );
        let node = nodes.get(id).ok_or(TaskError::MetadataInvalid {
            reason: "missing node",
        })?;
        for dependency in array(&node["deps"], "deps")? {
            let dependency_id = dependency["pkg"]
                .as_str()
                .ok_or(TaskError::MetadataInvalid {
                    reason: "dependency without pkg",
                })?;
            let package = packages
                .get(dependency_id)
                .ok_or(TaskError::MetadataInvalid {
                    reason: "dependency not in packages",
                })?;
            if is_normal(dependency)? && !is_proc_macro(package)? && visited.insert(dependency_id) {
                queue.push(dependency_id);
            }
        }
    }

    let mut shipped = Vec::with_capacity(visited.len());
    for id in visited.into_iter().filter(|id| !members.contains(id)) {
        shipped.push(shipped_crate(packages[id])?);
    }
    shipped.sort_by(|a, b| a.label.cmp(&b.label));
    assert!(
        shipped.windows(2).all(|pair| pair[0].label < pair[1].label),
        "labels unique"
    );
    Ok(shipped)
}

/// Reads one package's name, version, licence and licence texts.
fn shipped_crate(package: &Value) -> Result<Shipped, TaskError> {
    let field = |name: &'static str| {
        package[name]
            .as_str()
            .ok_or(TaskError::MetadataInvalid { reason: name })
    };
    let label = format!("{} {}", field("name")?, field("version")?);
    let licence = match (
        package["license"].as_str(),
        package["license_file"].as_str(),
    ) {
        (Some(expression), _) => expression.to_owned(),
        (None, Some(file)) => format!("see {file}"),
        (None, None) => String::from("unspecified"),
    };
    let manifest = PathBuf::from(field("manifest_path")?);
    let directory = manifest.parent().ok_or(TaskError::MetadataInvalid {
        reason: "manifest path has no parent",
    })?;
    let texts = licence_texts(directory)?;
    assert!(texts.len() <= LICENCE_FILES_PER_CRATE_MAX);
    assert!(!label.is_empty());
    Ok(Shipped {
        label,
        licence,
        texts,
    })
}

/// The licence and notice files at the top of a crate's directory, sorted by file name, with
/// line endings normalized to `\n` and trailing whitespace trimmed, so that identical texts
/// compare equal and the list comes out the same on every machine. Some crates' files have
/// `\r\n` endings on one machine and `\n` on another, depending on how they were unpacked.
fn licence_texts(directory: &Path) -> Result<Vec<String>, TaskError> {
    let io = |path: &Path| {
        let path = path.to_path_buf();
        move |error| TaskError::Io { path, error }
    };
    let mut paths = Vec::with_capacity(LICENCE_FILES_PER_CRATE_MAX);
    for entry in std::fs::read_dir(directory).map_err(io(directory))? {
        let path = entry.map_err(io(directory))?.path();
        let name = path
            .file_name()
            .map(|name| name.to_string_lossy().to_uppercase());
        let is_licence = name.is_some_and(|name| {
            ["LICENSE", "LICENCE", "COPYING", "NOTICE", "UNLICENSE"]
                .iter()
                .any(|prefix| name.starts_with(prefix))
        });
        if is_licence && path.is_file() {
            assert!(
                paths.len() < LICENCE_FILES_PER_CRATE_MAX,
                "too many licence files"
            );
            paths.push(path);
        }
    }
    paths.sort();

    let mut texts = Vec::with_capacity(paths.len());
    for path in &paths {
        let size = std::fs::metadata(path).map_err(io(path))?.len();
        assert!(
            size <= LICENCE_FILE_BYTES_MAX,
            "licence file is unexpectedly large"
        );
        let text = std::fs::read_to_string(path).map_err(io(path))?;
        let text = text.replace("\r\n", "\n");
        assert!(
            !text.contains('\r'),
            "bare carriage returns in {}",
            path.display()
        );
        texts.push(text.trim_end().to_owned());
    }
    Ok(texts)
}

/// Renders the Markdown list: a table of crates, then each distinct licence text once with
/// the crates that ship it.
fn render(shipped: &[Shipped]) -> String {
    let mut list = String::with_capacity(4 * 1024 * 1024);
    list.push_str(
        "# Third-party licences\n\n\
         Generated by `cargo xtask licences` from `Cargo.lock`. Don't edit it by hand.\n\n\
         These are the crates linked into the `sought` binary for x86_64 Linux.\n\n\
         | Crate | Licence |\n| --- | --- |\n",
    );
    let mut users_by_text: BTreeMap<&str, Vec<&str>> = BTreeMap::new();
    for dependency in shipped {
        writeln!(list, "| {} | {} |", dependency.label, dependency.licence).expect("String write");
        for text in &dependency.texts {
            users_by_text
                .entry(text.as_str())
                .or_default()
                .push(dependency.label.as_str());
        }
    }

    // Order texts by the first crate that uses them, so the file reads alphabetically.
    let mut sections: Vec<(&str, Vec<&str>)> = users_by_text.into_iter().collect();
    sections.sort_by(|a, b| a.1.cmp(&b.1));
    list.push_str("\n## Licence texts\n");
    for (text, users) in &sections {
        assert!(!users.is_empty());
        writeln!(
            list,
            "\n### Used by {}\n\n````text\n{text}\n````",
            users.join(", ")
        )
        .expect("String write");
    }
    assert!(list.ends_with('\n'));
    list
}

/// Indexes the objects in `value[key]` by their `id` field.
fn index_by_id<'a>(
    value: &'a Value,
    key: &'static str,
) -> Result<HashMap<&'a str, &'a Value>, TaskError> {
    let items = array(&value[key], key)?;
    let mut index = HashMap::with_capacity(items.len());
    for item in items {
        let id = item["id"]
            .as_str()
            .ok_or(TaskError::MetadataInvalid { reason: "no id" })?;
        index.insert(id, item);
    }
    assert!(index.len() <= items.len());
    Ok(index)
}

/// The strings in a JSON array.
fn string_set<'a>(value: &'a Value, key: &'static str) -> Result<HashSet<&'a str>, TaskError> {
    let items = array(value, key)?;
    let mut set = HashSet::with_capacity(items.len());
    for item in items {
        set.insert(
            item.as_str()
                .ok_or(TaskError::MetadataInvalid { reason: key })?,
        );
    }
    assert!(set.len() <= items.len());
    Ok(set)
}

/// The JSON array at `value`, or an error naming `key`.
fn array<'a>(value: &'a Value, key: &'static str) -> Result<&'a Vec<Value>, TaskError> {
    let items = value
        .as_array()
        .ok_or(TaskError::MetadataInvalid { reason: key })?;
    assert!(items.len() <= PACKAGES_MAX, "array is unexpectedly long");
    Ok(items)
}

/// Whether a resolved dependency edge is a normal one (linked), not build or dev only.
fn is_normal(dependency: &Value) -> Result<bool, TaskError> {
    let kinds = array(&dependency["dep_kinds"], "dep_kinds")?;
    assert!(!kinds.is_empty(), "every edge has at least one kind");
    Ok(kinds.iter().any(|kind| kind["kind"].is_null()))
}

/// Whether a package is a proc-macro, which runs in the compiler and isn't linked.
fn is_proc_macro(package: &Value) -> Result<bool, TaskError> {
    let targets = array(&package["targets"], "targets")?;
    assert!(!targets.is_empty(), "every package has a target");
    Ok(targets.iter().any(|target| {
        target["kind"]
            .as_array()
            .is_some_and(|kinds| kinds.iter().any(|k| k == "proc-macro"))
    }))
}
