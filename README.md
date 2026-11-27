# HTDemucs add-on for Subtitld

Separates the voice from the background (music and effects) of a video, for
[Subtitld](https://subtitld.org), with Meta's
[Hybrid Transformer Demucs](https://github.com/facebookresearch/demucs).
Offline, on the CPU, with no PyTorch. Subtitld then plays the voice and the
background on their own, and dubbing keeps the background under the new voice.

It serves the `audio.separate` task, like Subtitld's built-in ffmpeg
separator, but with a neural model in place of the mid/side trick: a voice in
the middle of the stereo image no longer takes the bass and the lead
instruments with it, and a mono video can be separated too.

## What it needs

- **Disk:** the model, 62 MB, downloads from Hugging Face on the first
  separation, at a pinned revision, checked by sha256, into Subtitld's model
  cache. An interrupted download resumes. `HF_ENDPOINT` points it at a mirror;
  `HTDEMUCS_MODEL_DIR` at a folder that already holds the file. While it
  separates, the add-on keeps the decoded sound in Subtitld's temporary folder:
  about 21 MB a minute of video.
- **Memory:** about 1.5 GB, whatever the length of the video: the sound goes
  through the model in 30-second pieces.
- **Time:** about as long as the video plays. On an Intel Core i7-13700T (8
  performance cores), a minute of video took 73 seconds, with other work
  running on the machine.

After the download nothing leaves the machine.

## What it gives back

Two 48 kHz mono FLAC files, as the built-in separator does: the voice
(HTDemucs' `vocals` stem), and the background, which is the rest of the mix
(the video's sound minus the voice). Singing counts as voice.

## Settings

| Setting | Default | |
|---|---|---|
| CPU threads | 0 | the performance cores on a CPU that has efficiency cores too, else one per core |

## How it runs the model

The model is run by [audio.cpp](https://github.com/0xShug0/audio.cpp)
(Apache-2.0), a C++ runtime on ggml, which the add-on calls through its C API
with ctypes. `tools/build_native.py` builds it from source at a pinned commit
with only the Demucs family compiled in. ggml picks the build for the
processor it runs on, from SSE4.2 to AVX-512.

ffmpeg (Subtitld's own) reads the video's first audio track, at 44.1 kHz
stereo. The model takes it in 30-second pieces, each overlapping the one
before by a second, and the overlaps are crossfaded, so no seam is heard; a
cancel stops it between two pieces. ffmpeg then writes the two files.

The model is HTDemucs with its weights in 8-bit (Q8_0), as audio.cpp's
project converted it. The add-on itself needs nothing but Python's standard
library.

## Building

Linux, in the AlmaLinux 8 container, so the archive runs on glibc 2.28 and
newer (needs Docker):

```bash
tools/build_linux.sh                      # audio.cpp, tests, the bundle, the archive
tools/test_archive.sh almalinux:8         # the archive, installed as Subtitld does, on AlmaLinux 8
```

`HTDEMUCS_TEST_MODELS_DIR` (a folder holding `htdemucs/HTDemucs-GGUF/`) also
has the archive's self-test run the model there. From source:

```bash
python tools/build_native.py              # Linux: tools/build_native_linux.sh
pip install -e '.[build,dev]'
pytest                                    # the tests marked `weights` run once the model is in the cache
pyinstaller pyinstaller.spec --noconfirm
dist/htdemucs-addon/htdemucs-addon --self-test
```

The tests need ffmpeg on `PATH`. The release workflow builds, proves and
publishes every platform on a tag `v<version>` matching `manifest.json`; a
manual run can build only some platforms (`targets`).
`tools/assemble_licences.py` fails the build when a native file in the bundle
has no notice.

## Licence

The add-on is Apache-2.0. The HTDemucs weights are MIT; audio.cpp is
Apache-2.0, with ggml, cJSON and libyaml (MIT) compiled in.
`THIRD_PARTY_LICENSES/` in each archive lists every file and its notice.
