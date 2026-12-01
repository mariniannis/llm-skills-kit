---
name: designing-interfaces
description: Designs user interfaces for any screen and input method - phone, tablet, desktop, web, smart TV and set-top boxes (10-foot UI, remote-control navigation), kiosks, car dashboards, smartwatches and voice - producing user flows, layout sketches, a small design system (colours, type, spacing, components) and accessibility checks before code. Use when the user asks for a UI, UX, screen, layout, mockup, wireframe, redesign, design system, "make it look good", TV app interface, "interfață", "design pentru televizor".
license: MIT
metadata:
  author: "Rozi"
  category: creation
  version: "1.0.0"
  portable: "any-llm"
  last-reviewed: "2026-12-01"
---

# Designing interfaces

An interface is good when the user reaches their goal without thinking about the interface. Design the flow first, the look second.

## Procedure

1. **Who, where, with what.** User, context (on the bus, on the sofa 3 m from a TV, at a counter), and input method (touch, mouse, keyboard, remote D-pad, voice).
2. **Top tasks.** List the 3 tasks that matter most. Each gets the shortest path; everything else can be one level deeper.
3. **Flow.** For each task, the sequence of screens and decisions (a simple list or diagram). Include the empty, loading, error and success states.
4. **Layout sketch.** Low-fidelity first: ASCII, a box diagram, or simple HTML with grey boxes. Agree on structure before colours.
5. **Design tokens.** A tiny system: 1 primary colour + neutrals, 2 font sizes for body and headings scale, a spacing scale (4/8/16/24/32), radius, and component list (button, input, card, list item, dialog). Reuse them everywhere.
6. **Apply the platform rules** below.
7. **Accessibility pass** (always): contrast, focus order, labels, text resizing, motion reduced on request.
8. **Prototype** in the target technology (HTML/CSS, a UI framework, or a design tool) and test the top tasks with one real person if possible.

## Platform rules

| Platform | Rules that matter most |
|---|---|
| Phone | thumb reach: primary actions at the bottom; touch targets 44-48 px (WCAG 2.2 sets 24 px as the absolute minimum); one column |
| Desktop / web | content width 60-80 characters for text; keyboard shortcuts for power users; responsive breakpoints |
| TV (10-foot UI) | readable from ~3 m: body text at least ~24 px at 1080p, high contrast, no thin fonts; everything reachable with up/down/left/right/OK/back; always-visible focus highlight; keep content inside the safe area (about 5% margin from edges); few items per screen; no hover; avoid text entry, offer phone pairing or QR codes |
| Kiosk | large targets, timeout back to the start screen, no way to exit to the OS, works without login |
| Car | glanceable in under 2 seconds, minimal text, voice first while driving |
| Watch | one glance, one action; complications over apps |
| Voice | short prompts, confirm before irreversible actions, always say what the user can say next |

## Output format

```
Users & context: ...
Top tasks: 1) ... 2) ... 3) ...
Flow (task 1): Screen A -> B -> success | error
Layout: <sketch>
Tokens: colours, type scale, spacing, components
Accessibility: contrast ok / focus order / labels / reduced motion
```

## Example (TV)

Training schedule on the club-room TV: one screen, no interaction needed. Today's sessions in 40 px text, next 7 days below in 28 px, club colour as accent on a dark background, auto-refresh every 5 minutes, clock in the corner, safe-area margins. Optional: D-pad left/right to change week, with a bold focus ring.

## Privacy & security

- Don't show personal data on shared screens (TVs, kiosks): first names or initials at most, nothing sensitive.
- Make consent and privacy choices as easy as acceptance; no dark patterns (pre-ticked boxes, hidden "reject").
- Mask sensitive fields (passwords, card numbers) and never put them in URLs or screenshots used for testing.
- Kiosks and TVs must log out or clear data automatically after use.

## Self-check

- [ ] Users, context and input method named
- [ ] Flows include empty, loading, error states
- [ ] Platform rules applied (TV: distance, D-pad, safe area)
- [ ] Contrast, focus, labels checked
- [ ] No personal data on shared screens; no dark patterns
