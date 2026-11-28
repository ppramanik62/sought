//! The glibc floor check: the release binary must run on Ubuntu 22.04, whose glibc is 2.35.
//! See "glibc floor" in docs/design-notes.md.

use std::fmt;
use std::path::Path;
use std::process::Command;

use crate::TaskError;

/// The newest glibc a release binary may need.
pub const FLOOR: Version = Version {
    major: 2,
    minor: 35,
    patch: 0,
};

/// The most lines of `readelf -V` output this check reads. A GPUI binary prints a few
/// hundred; far more means the output isn't what this check expects.
const READELF_LINES_MAX: usize = 100_000;

/// A glibc symbol version such as `GLIBC_2.2.5`, ordered by its numeric parts.
#[derive(Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Debug)]
pub struct Version {
    /// The first number.
    major: u32,
    /// The second number.
    minor: u32,
    /// The third number, 0 when the version has only two.
    patch: u32,
}

impl fmt::Display for Version {
    /// Writes the version as glibc names it: `2.35`, or `2.2.5` when it has a third part.
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        if self.patch == 0 {
            write!(formatter, "{}.{}", self.major, self.minor)
        } else {
            write!(formatter, "{}.{}.{}", self.major, self.minor, self.patch)
        }
    }
}

/// Fails unless every glibc symbol version the binary needs is at or below [`FLOOR`].
///
/// # Errors
///
/// [`TaskError::CommandNotStarted`] or [`TaskError::CommandFailed`] if `readelf` can't
/// run, [`TaskError::GlibcNotFound`] if it lists no glibc needs, and
/// [`TaskError::GlibcTooNew`] if any need is above the floor.
pub fn check_floor(binary: &Path) -> Result<(), TaskError> {
    let mut command = Command::new("readelf");
    command.arg("--version-info").arg("--wide").arg(binary);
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

    let text = String::from_utf8_lossy(&output.stdout);
    let Some(needed) = newest_needed(&text) else {
        return Err(TaskError::GlibcNotFound);
    };
    assert!(needed.major >= 2, "glibc 1 predates ELF symbol versioning");
    if needed <= FLOOR {
        eprintln!(
            "xtask: {} needs glibc {needed}, within the {FLOOR} floor",
            binary.display()
        );
        Ok(())
    } else {
        Err(TaskError::GlibcTooNew { needed })
    }
}

/// The newest `GLIBC_x.y[.z]` version named anywhere in `readelf` output, or `None` if
/// there are none. `GLIBC_PRIVATE` and other non-numeric names are skipped.
fn newest_needed(readelf_output: &str) -> Option<Version> {
    let mut newest: Option<Version> = None;
    for (line_index, line) in readelf_output.lines().enumerate() {
        assert!(
            line_index < READELF_LINES_MAX,
            "readelf output is unexpectedly long"
        );
        for word in line.split_whitespace() {
            if let Some(version) = word.strip_prefix("GLIBC_").and_then(parse_version) {
                newest = Some(newest.map_or(version, |found| found.max(version)));
            }
        }
    }
    if let Some(version) = newest {
        assert!(version.major > 0);
    }
    newest
}

/// Parses `2.35` or `2.2.5`. Anything else, including a fourth part, is `None`.
fn parse_version(text: &str) -> Option<Version> {
    let mut parts = text.split('.');
    let major = parts.next()?.parse().ok()?;
    let minor = parts.next()?.parse().ok()?;
    let patch = match parts.next() {
        Some(part) => part.parse().ok()?,
        None => 0,
    };
    if parts.next().is_some() {
        return None;
    }
    Some(Version {
        major,
        minor,
        patch,
    })
}

#[cfg(test)]
mod tests {
    //! Feeds `newest_needed` real-shaped `readelf -V` lines, valid and malformed, and checks
    //! it picks the numerically newest version, not the lexically last.

    use super::{FLOOR, Version, newest_needed, parse_version};

    #[test]
    fn picks_numerically_newest() {
        let output = "  0x0010:   Name: GLIBC_2.9  Flags: none  Version: 4\n\
                      0x0020:   Name: GLIBC_2.35  Flags: none  Version: 3\n\
                      0x0030:   Name: GLIBC_2.2.5  Flags: none  Version: 2\n";
        assert_eq!(
            newest_needed(output),
            Some(Version {
                major: 2,
                minor: 35,
                patch: 0
            })
        );
        assert_eq!(newest_needed(output), Some(FLOOR));
    }

    #[test]
    fn skips_private_and_malformed_names() {
        let output = "Name: GLIBC_PRIVATE\nName: GLIBC_2.x\nName: GLIBC_2.1.2.3\nName: GLIBC_\n";
        assert_eq!(newest_needed(output), None);
        assert_eq!(newest_needed(""), None);
    }

    #[test]
    fn newer_than_floor_compares_above_it() {
        let newer = parse_version("2.36").expect("valid version");
        let patched = parse_version("2.35.1").expect("valid version");
        assert!(newer > FLOOR);
        assert!(patched > FLOOR);
        assert!(parse_version("2.34").expect("valid version") < FLOOR);
    }
}
