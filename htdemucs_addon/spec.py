"""What this add-on runs: HTDemucs, through audio.cpp.

Copyright 2026 Subtitld contributors
SPDX-License-Identifier: Apache-2.0

Everything that differs between Subtitld's audio.cpp separators is here; the
rest of the package is the same in each of them.
"""

ENV_PREFIX = 'HTDEMUCS'              # options arrive as HTDEMUCS_<KEY>
MODEL_NAME = 'HTDemucs'

# audio.cpp: the family, the task its session runs, and the load options.
FAMILY = 'htdemucs'
CMAKE_MODEL = 'demucs'              # its target in audio.cpp's CMakeLists (AUDIOCPP_MODELS)
TASK = 'sep'
LOAD_OPTIONS: dict[str, str] = {}

# What the model takes and gives back. HTDemucs splits a 44.1 kHz stereo mix
# into four stems; the add-on keeps `vocals` and takes the rest of the mix as
# the background.
RATE = 44100
CHANNELS = 2
OUTPUT = 'vocals'                    # the named audio output; None for the session's single output

# The mix goes through in pieces of CHUNK_SEC, each overlapping the one before
# by OVERLAP_SEC, crossfaded: progress, a cancel between pieces, and memory
# that stays the same for a two-hour film.
CHUNK_SEC = 30.0
OVERLAP_SEC = 1.0

# How many frames the model's output lags its input; the add-on shifts it back
# so that the mix minus the voice leaves no echo of it in the background.
DELAY_FRAMES = 0

# The shortest piece the model takes; a shorter one (the end of a video, or a
# short clip) gets silence after it, which is cut off again.
MIN_PIECE_SEC = 0.0

# Where the weights come from: downloaded into the host's model cache on the
# first separation, from audio.cpp's model repository at a pinned revision,
# checked by sha256. (path in the repository, bytes, sha256)
MODEL_REPO = 'audio-cpp/audio.cpp-gguf'
MODEL_REVISION = 'dac3915042a8ddfbb79f87b108214fda57e4b753'
MODEL_DIRNAME = 'HTDemucs-GGUF'
MODEL_FILES = (
    ('HTDemucs-GGUF/htdemucs-q8_0.gguf', 61940768,
     'b0f532ac6e5f373aeb11fa0df73253251e133832d9c8b9942dc58f50bc5b4388'),
)
MODEL_FILE = 'htdemucs-q8_0.gguf'    # what audio.cpp loads, in that folder

# Weights in the archive instead (tools/build_native.py copies them from the
# audio.cpp tree): None here.
BUNDLED_WEIGHTS = None              # (folder, file) under assets/framework/audio_utilities
BUNDLED_SHA256 = None

# Memory and speed, for the messages.
RAM_GB = 1.5

# The weights' licence, in THIRD_PARTY_LICENSES/models/.
MODEL_LICENCE = 'MIT.txt'
