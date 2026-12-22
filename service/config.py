"""Runtime settings."""
MAX_BATCH = 64          # most events in one model call
MAX_WAIT_S = 0.040      # batching delay
SCORE_THRESHOLD = 0.8   # a frame at or above this is a "hit"
HITS_TO_ALERT = 3       # hits on one track before we alert
