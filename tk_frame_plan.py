# tk_frame_plan.py - standalone, no ComfyUI imports
import random

MODEL_RULES = {  # name: (stride, fps, offset)
    "LTX 2.3":           (8,  24, 1),
    "Wan 2.2 (A14B)":    (4,  16, 1),
    "Wan 2.2 (TI2V-5B)": (4,  24, 1),
    "MiniMax H3":        (17, 24, 5),
}

def plan_chunk(model, start_frame, end_frame, total_frames):
    stride, fps, offset = MODEL_RULES[model]
    real = end_frame - start_frame
    if not (0 <= start_frame < end_frame <= total_frames):
        raise ValueError(f"bad chunk [{start_frame},{end_frame}) of {total_frames}")

    k = max(0, -(-(real - offset) // stride))      # integer ceil
    gen = stride * k + offset
    extra = gen - real
    if gen > total_frames:
        raise ValueError(f"{model} needs {gen} frames for this chunk but clip has {total_frames}")

    pre  = min(extra // 2, start_frame)
    post = min(extra - pre, total_frames - end_frame)
    pre  = extra - post
    if pre > start_frame:
        raise ValueError("padding does not fit inside the clip")

    assert pre >= 0 and post >= 0 and pre + post == extra
    assert gen - pre - post == real
    return dict(frame_count=gen, start_trim=pre, end_trim=post, real=real,
                gen_start_frame=start_frame - pre, gen_end_frame=end_frame + post,
                padding_pre_ms=pre / fps * 1000, padding_post_ms=post / fps * 1000,
                actual_secs=gen / fps, fps=fps)

def selftest(trials=3000):
    checked = skipped = 0
    for model in MODEL_RULES:
        for _ in range(trials):
            total = random.randint(300, 5000)
            n = random.randint(1, 12)
            cuts = sorted(random.sample(range(1, total), n - 1))
            b = [0] + cuts + [total]
            try:
                plans = [plan_chunk(model, s, e, total) for s, e in zip(b, b[1:])]
            except ValueError:
                skipped += 1          # chunk too long/short for this clip: correctly rejected
                continue
            # kept ranges must tile the clip exactly
            kept = 0
            for (s, e), c in zip(zip(b, b[1:]), plans):
                assert c["gen_start_frame"] + c["start_trim"] == s
                assert c["gen_end_frame"] - c["end_trim"] == e
                assert 0 <= c["gen_start_frame"] and c["gen_end_frame"] <= total
                assert c["gen_end_frame"] - c["gen_start_frame"] == c["frame_count"]
                kept += c["real"]
            assert kept == total, f"{model}: kept {kept} != {total}"
            checked += 1
    print(f"ok: {checked} clips verified, {skipped} rejected as invalid")

if __name__ == "__main__":
    selftest()