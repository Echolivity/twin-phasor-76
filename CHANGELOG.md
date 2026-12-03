# Changelog: Twin Phasor 76

## Panel decoration finally visible in Live (2026-12-03, checked in Live 12 on the owner's PC)
- Found by loading builds in the owner's Live 12: an object earlier in the patcher's box list is drawn on top of later ones. The face came first, so every section plate, title, label, lamp and knob cap since the redesign was hidden behind it.
- All decoration now sits in the background layer, after every control, in reverse build order (face last). Checked in Live: sections, titles, labels, lamps and black knob caps show, centred in the dial rings, and every control stays on top. Test B19 checks the order.
- Gradient fills drew as empty in Live, so every plate is a solid colour.

## Bi-Phase look with depth (2026-12-03)
- New default theme `biphase` (owner's choice: vintage Bi-Phase): blue enamel face shaded top to bottom, brushed-silver rack ears, raised section plates (drop shadow, shaded fill, white outline, top highlight), charcoal switch blocks with lever colours when on (light blue A, cream B, white shared).
- Black knob caps with a silver rim and drop shadow sit inside each dial's arc.
- Layout re-fitted to how Live really draws dials: one fixed size (about 26 px arc, centred 29.5 px below the top of the control), measured on the owner's Live 12 screenshots. The dial rectangles are now 56 px tall, so values no longer run off the bottom (Mod Lo / Mod Hi) or collide with labels (Pedal); MODERN RANGE moved to the right-hand column. `tests/preview_layout.py` now draws dials the same way, and draws gradients.
- `--theme graphite` (hero blue) and `--theme classic` still build.

## Drive saturates; section frames and labels restored (2026-12-03, untested in Live)
- **Drive now does something.** Before, it only raised the level into the op-amp clipping and took it back off afterwards, so at normal levels it was nearly silent (about 2 % distortion at +24 dB on a −18 dBFS signal). Above 0 dB it now feeds a saturator with make-up gain: on a −18 dBFS sine, +12 dB gives about 1.5 % distortion and +24 dB about 11–19 % and roughly +5 dB; loud peaks are rounded off. At 0 dB or below the sound is exactly as before, so default sets are unaffected; sets saved with Drive above 0 dB will sound more driven.
- **Section frames and labels:** in Live they were missing in the two previous builds. Background panels and labels go back to the exact attributes of the 28 Nov build that showed them in Live (no ignoreclick on background objects).

## Native hero panel (2026-12-03, untested in Live)
- After the owner's Live test of the image panel: knobs overlapped their values, Live drew dark rings around them, and the faceplate image hid the section frames and labels.
- **Knobs:** back to Live's own dials, styled in the hero colours (navy track, blue arc for A, amber for B, cream needle and text). Live places the arc, name and value itself, so nothing overlaps, and LFO modulation rings show as usual.
- **Faceplate:** drawn natively: a blue gradient backing with opaque section frames. No PNG files are needed any more; the .amxd works on its own.
- Every colour is opaque, because Live appears to draw transparent colours as black. Test B18 now checks for native, fully visible dials; B19 still checks that decorative layers ignore clicks.

## Hero colours and click fix (2026-12-03, untested in Live)
- **Fix:** with the hardware panel, no control could be moved in Live (owner report, 3 Dec). Every decorative layer (faceplate and knob images, panels, labels) now ignores the mouse, so clicks reach the controls. New test B19.
- Faceplate, knobs and Live-drawn controls now use the colours of `assets/twin-phasor-76-hero.svg`: blue enamel face (#4059b5 to #26377e), cream legends, navy knobs with amber pointers, blue for Phasor A (#8ea7ff), amber for Phasor B (#e3b66a), navy recessed fields. `src/hwpanel.py` gains an optional vertical face gradient and knob colours. `--theme classic` is unchanged.

## Hardware-replica panel (2026-12-03, untested in Live)
- Graphite theme: rendered brushed-graphite faceplate with engraved section frames; every dial is an image knob (black, spun-aluminium cap) under the transparent live.dial graphics, whose names and values still show. The A/B colour coding, tabs, buttons, menus and readouts are unchanged; so are DSP, parameters, ids and banks.
- Images `tp76_*.png` / `tp76ret_*.png` (1x and @2x) are rendered by `src/render_panel.py` with the shared `src/hwpanel.py` and sit next to the devices. `--theme classic` builds are unchanged.
- Tests: B8 ignores the image-offset messages; new B18 checks the image knob under every dial. 25/25 build, 31/31 DSP.

## v0.9.0-beta (2026-11-27)
- **Starting points menu** in the header: 9 presets from the README's starting points. A plain menu that sets the existing controls, so there are no new parameters and saved sets are unaffected. Tests B17 (complete, in-range values) and T18 (every preset renders finite and below 0 dBFS).
- Licensed under GPL-3.0.

## UI redesign (2026-11-18, branch `ui-redesign`, untested in Live)
- New graphite interface: blue for Phasor A, amber for Phasor B, neutral for shared controls; larger primary dials; sections regrouped as Phasor A · Modulation · Phasor B · Output · Character; a header readout that follows B Input; Info View descriptions on every control.
- The original Bi-Phase colours remain available as `--theme classic`.
- Parameters unchanged: names, ranges, defaults, options, units, object IDs and order match S4 (test B14). The only display change: A On / B On read OFF/ON.
- DSP unchanged. See `docs/UI.md`.

## S4 (2026-11-17)
- Push/bank order is now performance-first, with named banks (Perform, Switch, Envelope, Output, Quirks 1–2). Saved values and sound are unchanged; only the Push layout differs.
- README: MIDI/key mapping and Push section, colour notes. `docs/OWNER_TESTS.md` results sheet.

## S3 (2026-11-17)
- Panel recoloured from a photo of an original unit: face #3750a9, white outlines and legends, charcoal blocks, light-blue/grey/red/cream lever colours, black knob caps, brighter red LEDs. No layout, sound or parameter change.

## S2 (2026-11-15): crash hotfix
- **Fixed:** Live 12.4.15 / Max 9.1.5 crashed on loading S1. The crash was inside Max's gen~ compiler while the patch loaded. The patch structure now follows Max's own conventions:
  - `obj-N` ids at both levels;
  - the gen~ inner patcher trimmed to the keys Max writes;
  - root parameter table and banks;
  - enum `parameter_mmax`.

  The owner confirmed S2/S3 load.
- **Fixed:** on/off buttons (footswitches, FULL WET, quirks) were momentary; they latch again.
- `tools/make_bisect.py`: a diagnostic ladder for any future load crash.

## S1 (2026-11-14): practical improvement sprint
- Added **ENV** sweep source (Amount, Attack, Release, UP/DOWN) and **QUAD** Sweep Sync. Settings from before S1 render bit-identically.
- Rejected an in-device stereo pan/width control (Live already covers it).

## RC1 (2026-11-14): remediation
- Working test suite with assertions; reproducible builds; sweep range 0.1–18 Hz everywhere.
- Fixed clicks on switches; fixed denormals.
- Native outputs 3/4 for routing to a separate channel. The `send~` Return device is kept as legacy.

## 0.1 (2026-11-14)
- First build.
