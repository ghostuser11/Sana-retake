# Product UI

Start with the real user action and the state after it. Inspect neighboring screens and existing components, tokens, copy and assets.

For a new screen choose one organizing idea. A dashboard may need fast scanning across rows. A portfolio may need uninterrupted space for the work. Test the first viewport without decorative layers. A viewer should still know where to look and what to do. Keep visual effects that communicate state, hierarchy or character. Remove only the elements that compete with the primary task.

Exercise the actual main interaction and a realistic failure. For saving, verify persistence after reload when required. Check compact and wide layouts, long real labels, keyboard focus, empty and loading states, contrast, motion preferences and overflow where applicable. Inspect screenshots and runtime errors. Distinguish a visual prototype from connected functionality. Use the engineering guide for data flow or service changes. For critique only, give concrete findings with screen location and consequence.

## Design pass

For a brand, establish a recognizable silhouette and check the smallest target in one color. For a landing page, show the actual object or interaction and a credible next step. For a dense product, keep comparisons aligned and do not hide record identity on a narrow screen. Respect a supplied design system.

Translate the chosen direction into a small set of semantic tokens. Try them on the longest real label, the smallest action and two different states. Check Cyrillic and Kazakh glyphs. On a form, keep user input through failure and avoid duplicate writes. In an editor preserve selection, undo and focus.

For a running local page, the [tool runner](runtime.md) can measure overflow, missing image loads and selected accessibility violations at phone and desktop sizes. Review both with the actual screen content. Manually test keyboard order, contrast over images, error recovery and the primary action. Do not infer usability from a numeric score.
