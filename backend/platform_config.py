"""Platform settings. Edit here to change what the simulator and features assume.

COEF values are ASSUMPTIONS taken from the public ranking descriptions (see README),
not measured Facebook numbers. Facebook does not publish its real weights.
"""
NAME = 'Facebook'
METRICS = ['reactions', 'comments', 'shares', 'clicks']
UNIT = 'people reached'
HOOK_MAX = 110          # target length of the first line (characters)
WORDS_CENTER, WORDS_WIDTH = (40, 35)   # words count where simulated engagement peaks
HASHTAG_MAX = 3
CTA_PATTERN = '\\b(share|comment|tag|tell us)\\b'
BASE_RATE = 5.0         # simulated weighted engagement per 1k people reached for a plain post
COEF = {'hook': 0.2, 'question': 0.3, 'media': 0.4, 'link': -0.3, 'words': 0.25, 'hashtags': -0.25, 'caps': -0.2, 'cta': 0.25, 'lines': 0.05, 'media_q': 0.15}
SOURCES = ['https://transparency.meta.com/features/explaining-ranking/fb-feed/', 'https://transparency.meta.com/features/explaining-ranking/fb-groups-feed/']
