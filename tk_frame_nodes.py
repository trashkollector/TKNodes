# tk_frame_nodes.py
# Put next to tk_frame_plan.py in your TKNodes folder and merge NODE_CLASS_MAPPINGS
# into your existing __init__.py.
#
# Rule: seconds never travel between nodes. Everything is integer frames on the
# source timeline; audio sample positions are derived from frames with
# round(frame * sr / fps) so rounding can never accumulate.

import torch

try:
    from .tk_frame_plan import plan_chunk, MODEL_RULES
except ImportError:  # running outside a package
    from tk_frame_plan import plan_chunk, MODEL_RULES


class TKCalcModelFrames:
    DESCRIPTION = (
        "Frame-exact chunk planner. Give it the chunk's real frame range on the source "
        "timeline; it returns the valid generation length for the model and the exact "
        "start/end trim. Clip edges are handled automatically (no padding before frame 0 "
        "or after the last frame; the remainder moves to the other side)."
    )

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "model": (list(MODEL_RULES.keys()), {"default": "LTX 2.3"}),
                "start_frame": ("INT", {"default": 0, "min": 0, "max": 10_000_000,
                                        "tooltip": "First source frame this chunk owns (inclusive)"}),
                "end_frame": ("INT", {"default": 24, "min": 1, "max": 10_000_000,
                                      "tooltip": "End of this chunk (exclusive). Next chunk's start_frame must equal this"}),
                "total_frames": ("INT", {"default": 24, "min": 1, "max": 10_000_000,
                                         "tooltip": "Total frames in the source clip"}),
            }
        }

    RETURN_TYPES = ("INT", "INT", "INT", "INT", "INT", "INT", "FLOAT", "FLOAT", "FLOAT", "INT")
    RETURN_NAMES = ("frame_count", "start_trim_frames", "end_trim_frames", "real_frames",
                    "gen_start_frame", "gen_end_frame", "padding_pre_ms", "padding_post_ms", "actual_secs", "fps")
    FUNCTION = "calc"
    CATEGORY = "TKNodes/video"

    def calc(self, model, start_frame, end_frame, total_frames):
        c = plan_chunk(model, start_frame, end_frame, total_frames)

        print(f"[TKCalcModelFrames] {model} | own [{start_frame},{end_frame}) = {c['real']}f of {total_frames} | "
              f"gen [{c['gen_start_frame']},{c['gen_end_frame']}) = {c['frame_count']}f | "
              f"trim start={c['start_trim']}f end={c['end_trim']}f | fps={c['fps']}")
        
        return (c["frame_count"], c["start_trim"], c["end_trim"], c["real"],
                c["gen_start_frame"], c["gen_end_frame"], c["padding_pre_ms"], c["padding_post_ms"],
                c["actual_secs"], c["fps"])


class TKTrimToPlan:
    DESCRIPTION = (
        "Trims start/end frames exactly as planned by TKCalcModelFrames and raises an error "
        "if the result is not exactly real_frames (catches decode/loop-carry surprises)."
    )

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                "start_trim_frames": ("INT", {"default": 0, "min": 0, "max": 99999}),
                "end_trim_frames": ("INT", {"default": 0, "min": 0, "max": 99999}),
                "real_frames": ("INT", {"default": 1, "min": 1, "max": 10_000_000}),
            },
            "optional": {
                "idx": ("INT", {"default": 0, "min": 0, "max": 9999, "tooltip": "For logging only"}),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("image",)
    FUNCTION = "trim"
    CATEGORY = "TKNodes/video"

    def trim(self, image, start_trim_frames, end_trim_frames, real_frames, idx=0):
        n = image.shape[0]
        kept = n - start_trim_frames - end_trim_frames
        print(f"[TKTrimToPlan] idx={idx} | {n} -> {kept} (start={start_trim_frames}f end={end_trim_frames}f) expected {real_frames}")
        if kept != real_frames:
            raise ValueError(
                f"[TKTrimToPlan] idx={idx}: got {n} frames, trimming "
                f"{start_trim_frames}+{end_trim_frames} leaves {kept}, expected {real_frames}. "
                f"The sampler/decode returned a different frame count than requested."
            )
        return (image[start_trim_frames:n - end_trim_frames],)




class TKAudioSliceFrames:
    DESCRIPTION = (
        "Slices audio by absolute frame range [gen_start, gen_end) using "
        "round(frame * sample_rate / fps). Output length is exact; any part outside the "
        "source audio is zero-padded."
    )

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "audio": ("AUDIO", {"tooltip": "full audio source"}),
                "gen_start_frame": ("INT", {"default": 0, "min": 0, "max": 10_000_000}),
                "gen_end_frame": ("INT", {"default": 24, "min": 1, "max": 10_000_000}),
                "fps": ("INT", {"default": 24, "min": 1, "max": 240}),
            }
        }

    RETURN_TYPES = ("AUDIO",)
    RETURN_NAMES = ("audio",)
    FUNCTION = "slice"
    CATEGORY = "TKNodes/audio"

    def slice(self, audio, gen_start_frame, gen_end_frame, fps):
        wf = audio["waveform"]            # [B, C, T]
        sr = int(audio["sample_rate"])
        a = round(gen_start_frame * sr / fps)
        b = round(gen_end_frame * sr / fps)
        want = b - a
        t = wf.shape[-1]

        seg = wf[..., max(0, a):min(b, t)]
        pad_front = max(0, -a)
        pad_back = want - seg.shape[-1] - pad_front
        if pad_front or pad_back > 0:
            seg = torch.nn.functional.pad(seg, (pad_front, max(0, pad_back)))
        print(f"[TKAudioSliceFrames] frames [{gen_start_frame},{gen_end_frame}) -> samples [{a},{b}) = {seg.shape[-1]} "
              f"({seg.shape[-1] / sr:.4f}s) pad_front={pad_front} pad_back={max(0, pad_back)}")
        return ({"waveform": seg, "sample_rate": sr},)


