//! The app's colours. Raw colour values live only in this file; views refer to them by
//! token, as `docs/ui-design.md` requires.
//!
//! The palette is monochrome: Radix's 12-step neutral gray scale, in a light and a dark
//! variant. Only the tokens a view uses are defined; the rest are added as views need them.

use gpui::{Rgba, WindowAppearance, rgb};

/// The colour tokens for one appearance (light or dark).
pub struct Palette {
    /// `gray-1`: the window background.
    pub window_background: Rgba,
}

impl Palette {
    /// Returns the palette for the window's current system appearance. The vibrant variants
    /// (macOS only) map to plain light and dark, because the palette has no hue to vary.
    pub fn for_appearance(appearance: WindowAppearance) -> Palette {
        let palette = match appearance {
            WindowAppearance::Light | WindowAppearance::VibrantLight => Palette {
                window_background: rgb(0x00fc_fcfc),
            },
            WindowAppearance::Dark | WindowAppearance::VibrantDark => Palette {
                window_background: rgb(0x0011_1111),
            },
        };
        assert!(
            (palette.window_background.a - 1.0).abs() < f32::EPSILON,
            "opaque window"
        );
        palette
    }
}

#[cfg(test)]
mod tests {
    //! Checks that every system appearance maps to exactly one of the two palettes.

    use super::Palette;
    use gpui::WindowAppearance;

    #[test]
    fn appearances_map_to_light_and_dark() {
        let light = Palette::for_appearance(WindowAppearance::Light).window_background;
        let dark = Palette::for_appearance(WindowAppearance::Dark).window_background;
        let vibrant_light = Palette::for_appearance(WindowAppearance::VibrantLight);
        let vibrant_dark = Palette::for_appearance(WindowAppearance::VibrantDark);
        assert_eq!(light, vibrant_light.window_background);
        assert_eq!(dark, vibrant_dark.window_background);
        assert_ne!(light, dark);
    }
}
