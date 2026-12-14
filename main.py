"""Lock the Character, Lock the Look (rebuild): still-first character-lock formula.

Still first, animate second: identity anchors are proven in three test
stills before any motion is generated, so drift is caught while it is
still cheap to fix. Writes the 995-character formula to /output/entry.txt.
"""

import os

ENTRY = 'LOCK THE LOOK: still first,animate second\n1 IDENTITY (verbatim): "Tova,60,silver bun,brass glasses,long nose,green cardigan,4-heads-tall,#2F6F4E/#F2E3C6/#8A4B2A,flat 2D". Sheet front/side/back,6 expr,3 poses; best=hero.\n2 TEST 3 stills (close/wide/action): "CHARACTER:[identity] ACTION:[verb+expr] CAMERA:[35mm eye-level] LIGHT:soft daylight STYLE:flat 2D,seed 42,ref=hero 0.85. NEGATIVE:new face/hair/outfit,extra fingers". Gate: all anchors match hero in all 3 or ref up,motion down,retest.\n3 SHOTS: still/shot,animate approved only,4-6s low motion; seed/ref/LoRA 0.8 fixed; wardrobe/props/bg lock; start on prior last frame,cut on action.\n4 VOICE: one clone [warm,older,140wpm] take 1; lines <=10 words,0.3s pauses,before faces; lip-sync to audio; ambience -24dB,music -12dB,SFX on visible hits.\n5 QC: first/mid/last vs hero,1 anchor wrong=regenerate; 2x upscale,24fps interp,deflicker,fix hands/eyes; 1080x1920 CRF18,-14 LUFS.\nFIX drift=ref up; flicker=lock seed; voice=take-1; lips=shorten.'


def main():
    # Gate: one UTF-8 text, 1-1000 characters, not whitespace-only.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip(), len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
