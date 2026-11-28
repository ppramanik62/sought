//! Sought's engine: everything that indexes and searches a vault, with no UI, no D-Bus and
//! no GPUI, so that it can be driven headless by the app, by tests and by the evaluation
//! gate alike.
//!
//! The public interface is designed in ticket 20 ("Engine interface, designed twice") before
//! any engine code is written. Until then this crate is deliberately empty.

#![forbid(unsafe_code)]
