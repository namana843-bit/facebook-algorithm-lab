# Facebook Algorithm Lab

Compare post drafts against what Meta says Facebook Feed ranking looks at, log your real posts, and train a tiny neural net on your own results.

Open `index.html` in a browser. No install, no server, nothing leaves your device (data is saved in your browser only). It never posts to Facebook.

## What is inside
1. **Draft score (0-100).** A rule-of-thumb checklist from the signals in the public sources below. It is a heuristic, not Facebook's real score.
2. **How ranking works.** A short summary of the official or public description.
3. **Editable weights** for the engagement numbers you log.
4. **Post log + tiny neural net.** Log your real posts. After 8 posts, a small 7-input neural network (one hidden layer, trained in your browser) learns which draft traits go with higher weighted engagement per 1k reach (people reached) for *your* account and estimates new drafts. With few posts it will be noisy.

## Honest limits
- Meta publishes the steps and example signals, not weights. The weights below are illustrative and editable.
- No virality guarantee. No live trend data.
- The neural net learns only from your own logged posts, not from Facebook data.

## Sources
- [Facebook Feed AI system](https://transparency.meta.com/features/explaining-ranking/fb-feed/)
- [Facebook Groups Feed](https://transparency.meta.com/features/explaining-ranking/fb-groups-feed/)
- [Our approach to explaining ranking](https://transparency.meta.com/features/explaining-ranking)
