//! The `sought` binary: GPUI views over a headless app state, plus desktop integration and
//! the command line.
//!
//! For now it opens one empty window that follows the system light or dark theme. The app
//! state is designed in ticket 21 before any view is built on it.

#![forbid(unsafe_code)]

mod theme;

use gpui::{
    App, AppContext as _, Bounds, Context, IntoElement, Render, Styled as _, Subscription,
    TitlebarOptions, Window, WindowBackgroundAppearance, WindowBounds, WindowKind, WindowOptions,
    div, px, size,
};

/// The desktop application ID. Wayland compositors and the `.desktop` file match windows
/// to the launcher entry by it, so it must never change once released.
const APP_ID: &str = "io.github.ppramanik62.Sought";

/// The window title, which is also the product name.
const WINDOW_TITLE: &str = "Sought";

/// The window's size on first launch, in logical pixels.
const WINDOW_WIDTH_PX: f32 = 1040.0;
/// See [`WINDOW_WIDTH_PX`].
const WINDOW_HEIGHT_PX: f32 = 720.0;

/// The smallest size the user can shrink the window to, in logical pixels. Narrow layouts
/// are ticket 42; this floor only keeps the window from collapsing to nothing.
const WINDOW_WIDTH_PX_MIN: f32 = 360.0;
/// See [`WINDOW_WIDTH_PX_MIN`].
const WINDOW_HEIGHT_PX_MIN: f32 = 320.0;

const _: () = assert!(WINDOW_WIDTH_PX_MIN > 0.0);
const _: () = assert!(WINDOW_HEIGHT_PX_MIN > 0.0);
const _: () = assert!(WINDOW_WIDTH_PX_MIN < WINDOW_WIDTH_PX);
const _: () = assert!(WINDOW_HEIGHT_PX_MIN < WINDOW_HEIGHT_PX);

/// Opens the main window and runs the GPUI event loop until the last window closes.
///
/// # Panics
///
/// Never by design. If the window can't be opened (no display server, no GPU adapter), it
/// prints why to stderr and exits with status 1 instead.
fn main() {
    assert!(
        APP_ID.starts_with("io.github."),
        "app ID is reverse DNS of the repo host"
    );
    assert!(!WINDOW_TITLE.is_empty());

    gpui_platform::application().run(|cx: &mut App| {
        gpui_component::init(cx);

        let opened = cx.open_window(main_window_options(cx), |window, cx| {
            cx.new(|cx| EmptyView::new(window, cx))
        });
        match opened {
            Ok(_handle) => cx.activate(true),
            Err(error) => {
                eprintln!("sought: could not open a window: {error:#}");
                std::process::exit(1);
            }
        }
    });
}

/// The options for the main window, with every field spelled out so that a change to GPUI's
/// defaults can't change the window underneath us.
fn main_window_options(cx: &App) -> WindowOptions {
    let window_size = size(px(WINDOW_WIDTH_PX), px(WINDOW_HEIGHT_PX));
    let window_size_min = size(px(WINDOW_WIDTH_PX_MIN), px(WINDOW_HEIGHT_PX_MIN));
    assert!(window_size_min.width < window_size.width);
    assert!(window_size_min.height < window_size.height);

    WindowOptions {
        window_bounds: Some(WindowBounds::Windowed(Bounds::centered(
            None,
            window_size,
            cx,
        ))),
        titlebar: Some(TitlebarOptions {
            title: Some(WINDOW_TITLE.into()),
            appears_transparent: false,
            traffic_light_position: None,
        }),
        focus: true,
        show: true,
        kind: WindowKind::Normal,
        is_movable: true,
        app_owns_titlebar_drag: false,
        // GPUI's own defaults, restated: about 30 fps while inactive or on low power, and
        // 60 fps under thermal pressure.
        inactive_frame_interval: Some(std::time::Duration::from_micros(33_333)),
        low_power_frame_interval: Some(std::time::Duration::from_micros(33_333)),
        thermal_frame_interval: Some(std::time::Duration::from_micros(16_667)),
        is_resizable: true,
        is_minimizable: true,
        display_id: None,
        window_background: WindowBackgroundAppearance::Opaque,
        app_id: Some(APP_ID.to_owned()),
        window_min_size: Some(window_size_min),
        window_decorations: None,
        icon: None,
        tabbing_identifier: None,
        use_display_p3: false,
    }
}

/// The window's only view until search is built: an empty surface in the window
/// background colour, repainted when the system switches between light and dark.
struct EmptyView {
    /// Keeps the light/dark observer registered for as long as the view lives.
    _appearance_observer: Subscription,
}

impl EmptyView {
    /// Creates the view and subscribes it to the window's appearance changes.
    fn new(window: &mut Window, cx: &mut Context<Self>) -> EmptyView {
        let appearance_observer =
            cx.observe_window_appearance(window, |_view, _window, cx| cx.notify());
        EmptyView {
            _appearance_observer: appearance_observer,
        }
    }
}

impl Render for EmptyView {
    /// Fills the window with the background colour for the current light or dark theme.
    fn render(&mut self, window: &mut Window, _cx: &mut Context<Self>) -> impl IntoElement {
        let palette = theme::Palette::for_appearance(window.appearance());
        div().size_full().bg(palette.window_background)
    }
}
