//! Repo tooling, run as `cargo xtask <task>`. Tooling is Rust rather than shell so that it
//! behaves the same on every machine (design standards, "Tooling").
//!
//! Tasks:
//!
//! - `ci`: everything CI checks that doesn't need a release build: formatting, clippy with
//!   warnings denied, tests, `cargo deny` and an up-to-date third-party licence list.
//! - `glibc-floor <binary>`: fails if the binary needs a glibc newer than 2.35.
//! - `licences [--check]`: writes `THIRD-PARTY-LICENSES.md`, or with `--check` fails if
//!   the committed file is out of date.

#![forbid(unsafe_code)]

mod glibc;
mod licences;

use std::ffi::OsString;
use std::fmt;
use std::path::{Path, PathBuf};
use std::process::{Command, ExitCode};

/// Runs the task named on the command line and turns its outcome into the exit status.
fn main() -> ExitCode {
    let arguments: Vec<String> = std::env::args().skip(1).collect();
    let outcome = match Task::parse(&arguments) {
        Ok(task) => task.run(),
        Err(error) => Err(error),
    };
    match outcome {
        Ok(()) => ExitCode::SUCCESS,
        Err(error) => {
            eprintln!("xtask: {error}");
            ExitCode::FAILURE
        }
    }
}

/// One task the xtask can run, parsed from the command line.
enum Task {
    /// The checks CI runs before the release build.
    Ci,
    /// Checks the glibc symbol versions the given binary needs.
    GlibcFloor {
        /// The ELF binary to inspect.
        binary: PathBuf,
    },
    /// Writes the third-party licence list, or checks it.
    Licences {
        /// What to do with the generated list.
        mode: licences::Mode,
    },
}

impl Task {
    /// Parses the arguments after `cargo xtask`.
    ///
    /// # Errors
    ///
    /// [`TaskError::Usage`] if the task name is unknown or its arguments are wrong.
    fn parse(arguments: &[String]) -> Result<Task, TaskError> {
        let words: Vec<&str> = arguments.iter().map(String::as_str).collect();
        match words.as_slice() {
            ["ci"] => Ok(Task::Ci),
            ["glibc-floor", binary] => Ok(Task::GlibcFloor {
                binary: PathBuf::from(binary),
            }),
            ["licences"] => Ok(Task::Licences {
                mode: licences::Mode::Write,
            }),
            ["licences", "--check"] => Ok(Task::Licences {
                mode: licences::Mode::Check,
            }),
            _ => Err(TaskError::Usage),
        }
    }

    /// Runs the task from the workspace root.
    ///
    /// # Errors
    ///
    /// Whatever the task's first failing step returns.
    fn run(&self) -> Result<(), TaskError> {
        let root = workspace_root();
        assert!(
            root.join("Cargo.toml").is_file(),
            "workspace root has a manifest"
        );
        match self {
            Task::Ci => ci(&root),
            Task::GlibcFloor { binary } => glibc::check_floor(binary),
            Task::Licences { mode } => licences::run(&root, *mode),
        }
    }
}

/// Runs every CI check that doesn't need a release build, stopping at the first failure.
/// The release build and `glibc-floor` run separately, inside the `ubuntu:22.04` container,
/// because the glibc floor only means something on the oldest supported distro.
///
/// # Errors
///
/// The first failing check.
fn ci(root: &Path) -> Result<(), TaskError> {
    let steps: [&[&str]; 5] = [
        &["fmt", "--all", "--check"],
        &[
            "clippy",
            "--workspace",
            "--all-targets",
            "--locked",
            "--",
            "-D",
            "warnings",
        ],
        &["test", "--workspace", "--locked"],
        &["deny", "--locked", "check"],
        &["xtask", "licences", "--check"],
    ];

    for step in steps {
        assert!(!step.is_empty());
        run_command(Command::new(cargo()).args(step).current_dir(root))?;
    }
    Ok(())
}

/// Runs a command to completion with inherited stdio and checks its exit status.
///
/// # Errors
///
/// [`TaskError::CommandNotStarted`] if it can't be spawned, [`TaskError::CommandFailed`]
/// if it exits unsuccessfully.
fn run_command(command: &mut Command) -> Result<(), TaskError> {
    let line = command_line(command);
    assert!(!line.is_empty());
    eprintln!("xtask: running {line}");

    match command.status() {
        Ok(status) => {
            if status.success() {
                Ok(())
            } else {
                Err(TaskError::CommandFailed {
                    line,
                    status: status.to_string(),
                })
            }
        }
        Err(error) => Err(TaskError::CommandNotStarted { line, error }),
    }
}

/// The command as a person would type it, for messages.
fn command_line(command: &Command) -> String {
    let mut line = command.get_program().to_string_lossy().into_owned();
    for argument in command.get_args() {
        line.push(' ');
        line.push_str(&argument.to_string_lossy());
    }
    assert!(!line.is_empty());
    line
}

/// The `cargo` that is running this xtask, so nested calls use the same toolchain.
fn cargo() -> OsString {
    let cargo = std::env::var_os("CARGO").unwrap_or_else(|| OsString::from("cargo"));
    assert!(!cargo.is_empty());
    cargo
}

/// The workspace root: the parent of this crate's directory.
fn workspace_root() -> PathBuf {
    let manifest_directory = Path::new(env!("CARGO_MANIFEST_DIR"));
    let root = manifest_directory
        .parent()
        .expect("xtask lives one level below the root");
    assert!(manifest_directory.ends_with("xtask"));
    root.to_path_buf()
}

/// Everything that can make a task fail. Each variant's message says what to do next.
enum TaskError {
    /// The command line didn't name a known task.
    Usage,
    /// A command couldn't be started, usually because the tool isn't installed.
    CommandNotStarted {
        /// The command as typed.
        line: String,
        /// Why spawning failed.
        error: std::io::Error,
    },
    /// A command ran and exited unsuccessfully. Its own output says why.
    CommandFailed {
        /// The command as typed.
        line: String,
        /// The exit status, as the OS describes it.
        status: String,
    },
    /// The binary needs a glibc newer than the supported floor.
    GlibcTooNew {
        /// The newest glibc version the binary needs.
        needed: glibc::Version,
    },
    /// `readelf` listed no glibc version needs, so the check can't vouch for the binary.
    GlibcNotFound,
    /// `cargo metadata` output didn't have the shape this tool expects.
    MetadataInvalid {
        /// What was missing or malformed.
        reason: &'static str,
    },
    /// The committed licence list differs from what the dependency tree produces now.
    LicencesOutdated,
    /// A file couldn't be read or written.
    Io {
        /// The file.
        path: PathBuf,
        /// What went wrong.
        error: std::io::Error,
    },
}

impl fmt::Display for TaskError {
    /// Says what failed and, where it isn't obvious, what to do about it.
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            TaskError::Usage => write!(
                formatter,
                "usage: cargo xtask (ci | glibc-floor <binary> | licences [--check])"
            ),
            TaskError::CommandNotStarted { line, error } => {
                write!(
                    formatter,
                    "could not start `{line}` (is it installed?): {error}"
                )
            }
            TaskError::CommandFailed { line, status } => {
                write!(formatter, "`{line}` failed with {status}")
            }
            TaskError::GlibcTooNew { needed } => write!(
                formatter,
                "the binary needs glibc {needed}, newer than the {} floor; build it in the \
                 ubuntu:22.04 container",
                glibc::FLOOR
            ),
            TaskError::GlibcNotFound => {
                write!(
                    formatter,
                    "readelf listed no GLIBC_ version needs; is this a glibc ELF?"
                )
            }
            TaskError::MetadataInvalid { reason } => {
                write!(formatter, "unexpected `cargo metadata` output: {reason}")
            }
            TaskError::LicencesOutdated => write!(
                formatter,
                "THIRD-PARTY-LICENSES.md is out of date; run `cargo xtask licences` and commit it"
            ),
            TaskError::Io { path, error } => write!(formatter, "{}: {error}", path.display()),
        }
    }
}
