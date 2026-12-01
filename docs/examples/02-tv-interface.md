# Walkthrough: an interface for a smart TV

*Illustrative walkthrough. Your model's exact words will differ.*

**You:** "Design a TV app for our gym that shows today's classes and lets members book with the remote."

`designing-interfaces` asks three things first: who watches (members in the lobby, 2-4 m away), with what (TV remote: arrows, OK, Back), and what matters most (see today's classes; book one; see if it's full).

What it produces:

```
┌──────────────────────────────────────────────────────────┐
│  TODAY · Tuesday                                   18:42 │
│                                                          │
│  ▶ 19:00  Spinning        Room A     4 spots left        │  <- focused: thick outline
│    19:30  Yoga            Room B     FULL                │
│    20:00  HIIT            Room A     11 spots left       │
│                                                          │
│  OK = book   ←/→ = other days   Scan QR to sign in       │
└──────────────────────────────────────────────────────────┘
```

- **10-foot rules:** body text about 28 px at 1080p, high contrast, no thin fonts, everything inside a 5% safe area.
- **Remote only:** every action reachable with arrows + OK + Back; the focus outline is always visible.
- **No typing on a TV:** members sign in by scanning a QR code with their phone.
- **Privacy on a shared screen:** the TV never shows who booked, only how many spots are left; the session signs out after 60 seconds idle.
