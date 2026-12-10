# UI/UX design

Status: **PROPOSED**. Mobile first: design at 812×375 landscape phone, then scale up. Thumb zones: primary actions bottom-right, navigation bottom-left, info top.

## Principles
1. **One context button.** A big CALL button (bottom-right) appears when something is callable; otherwise it shows the most useful action (Place, Admire, Trade).
2. **Rarity is color + word + icon**, never color alone (color-blind safe): tier color band, size-class word, coat icon, trait badge.
3. **Numbers you can brag with**: "Top 0.06%", "1 in 888,800". (V3.2.1 correction: these example numbers were wrong; see [SIZE_RARITY_CORRECTIONS §5](../08_HANDOFF/V3_2_1/SIZE_RARITY_CORRECTIONS.md#5-card-specification-corrected).)
4. **No reading needed for the core loop.** Icons, arrows, rings.
5. Min touch target 44×44 pt; text ≥ 14 pt on phones.

## Screen list
| Screen | Purpose | Priority |
|---|---|---|
| HUD | Coins, next migration timer, Grand counter, menu buttons, CALL | MVP |
| Migration banner + compass | Herd sighted, where to go | MVP |
| Quick card (tap creature in world) | Species, size class, coat, trait, "Call" | MVP |
| Calling Circle overlay | Your chance %, Bond meter, entrants, timer | MVP |
| Collection | Grid of owned creatures; sort by rarity/size/income; filter by species/habitat | MVP |
| Inspection card | Hero screen: everything about one creature, share pose | MVP |
| Compare | Two cards side by side | MVP |
| Sanctuary edit | Drag creatures to spots; buy spots/habitat levels | MVP |
| Trade | Two offer panels, Ready/Review/Confirm | MVP |
| Shop | Passes, products, decor; odds "Info" where required | MVP (passes), Phase 6 (rest) |
| Field Journal | Species × size-class grid | MVP |
| Daily tasks | 3 tasks + streak | MVP |
| Settings | Audio, graphics quality, banners on/off, reduced motion | MVP |
| Tutorial | 5 guided steps (below) | MVP |

## Wireframes (phone landscape)

### HUD
```
┌──────────────────────────────────────────────────────────────┐
│ 🪙 41,200 (+38/s)        HERD IN 1:42  ·  GRAND IN 3 herds    │
│                                                     [≡ Menu] │
│                                                              │
│                        (3D world)                            │
│                                                              │
│ [📒 Collection]                                  ╭──────────╮ │
│ [🏡 Sanctuary]                                   │  CALL    │ │
│ [🔁 Trade] [🛒 Shop]                             │ (hold)   │ │
│                                                  ╰──────────╯ │
└──────────────────────────────────────────────────────────────┘
```

### Inspection card (hero)
```
┌───────────────────────────── CLOVERTAIL ─────── COMMON ▮▯▯▯▯ ┐
│ ┌─────────────────────┐  SIZE   1.942×   COLOSSAL            │
│ │                     │         Top 0.06% of Clovertails     │
│ │   (3D viewport,     │         ▁▂▅█▅▂▁  ← you are here ▲    │
│ │    rotate/zoom)     │  COAT   ✦ Gilded (1 in 400)          │
│ │                     │  TRAIT  🪙 Thrifty (+30% income)      │
│ └─────────────────────┘  STAGE  Adult → Elder in 2h 10m      │
│  RARITY  1 in 888,800    INCOME 6.4/s                        │
│  Claimed by Maya · 2 Mar 2027 · Leader of a Grand Migration  │
│  Records: server #1 · global #14                             │
│ [Place] [Compare] [Lock 🔒] [Nickname] [Release]      [Share] │
└──────────────────────────────────────────────────────────────┘
```

### Calling Circle overlay
```
          ┌──────── LEADER: SUNSTAG (EPIC) ────────┐
          │  Hold CALL inside the circle  ⏱ 0:14   │
          │  Your chance: 23%   ▓▓▓▓▓░░░░░░░░       │
          │  Bond 1.75×  (+0.25 if you miss)        │
          │  6 rangers calling                      │
          └─────────────────────────────────────────┘
```

### Trade
```
┌──────── YOU GIVE ────────┐   ┌──────── YOU GET ─────────┐
│ [card][card][  +  ]      │   │ [card][card]             │
│ Coins: 0                 │   │ Coins: 5,000 (−5% fee)   │
│ Rarity total 1 in 2.1k   │   │ Rarity total 1 in 18k    │
│ [ READY ✔ ]              │   │ Maya: READY ✔            │
└──────────────────────────┘   └──────────────────────────┘
 ⚠ Lopsided trade: hold to confirm      [Cancel]  [Confirm (5)]
```

## Tutorial (target ≤ 3 minutes, no text walls)
1. Ranger Wren (NPC) points to the herd: "Hold CALL near one!" (a scripted tutorial herd arrives in 20 s, not 5 min).
2. Claim → creature walks home with you → "Tap a spot to place it."
3. Coins tick up → "Buy a new spot."
4. Real migration → Leader → "Join the Circle!" (first Circle for a new player gives Bond 2.0×, a gentle first-win boost).
5. Inspection card reveal: "Every creature is one of a kind. Check its size!"

## Mobile layout rules
- Safe-area insets respected (notches).
- Collection grid 3 columns on phones, 6 on PC.
- Bottom sheets instead of full-screen modals where possible; one modal at a time.
- Haptics on claim and win (where supported).

## Accessibility
Color + icon + text for rarity; reduced-motion option disables screen shake and herd camera nudges; scalable UI (Small/Default/Large).
