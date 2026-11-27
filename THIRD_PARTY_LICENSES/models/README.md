# The model

The add-on downloads HTDemucs the first time a video is separated; none of it
is in this archive. It is Meta's [Hybrid Transformer Demucs](https://github.com/facebookresearch/demucs)
(`htdemucs`), released under the MIT licence ([MIT.txt](MIT.txt)), as converted
to GGUF by the audio.cpp project and published in
[audio-cpp/audio.cpp-gguf](https://huggingface.co/audio-cpp/audio.cpp-gguf),
which lists it under the same licence. It is fetched at the revision
`spec.MODEL_REVISION` names (in the add-on's source, `htdemucs_addon/spec.py`)
and checked against its pinned sha256.

| File | What it is | When it downloads |
|------|------------|-------------------|
| `HTDemucs-GGUF/htdemucs-q8_0.gguf` (62 MB) | HTDemucs with its weights in 8-bit (Q8_0): splits a mix into vocals, drums, bass and the rest | The first separation |
