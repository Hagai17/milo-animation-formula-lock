from pathlib import Path

ENTRY = """Milo & Rain Lantern: locks verbatim every scene.
CHAR: Milo, round orange tabby, head=1/3 body, short legs, cream muzzle/belly/paws/tail-tip, exactly 3 forehead stripes, green eyes, nicked left ear, teal scarf.
LOOK: painted 2D storybook, indigo rain #243447, amber lantern #FFD27A key, wet reflections, rim, 35mm eye-level.
SOUND: 1 rain loop(-18dB)+220Hz hum(-24dB,tracks glow)+piano/music-box E-G-B(-12dB)+1 meow sample; no dialogue; 12f crossfades.
PROMPT=[CHAR]+[LOOK]+1 action+1 cam move+rain/glow; no morph/extra limbs/text/photoreal.
FLOW(seed417): Flux sheet(turnaround)→5 keys→Kling img2vid(char-ref.85,style.6,16:9,1080p24,5s,motion4/10;last frame N=first N+1)→QC 0/mid/end vs sheet(stripes/ear/scarf),redo drift→DaVinci 1 LUT+same stems.
SCENES(5s ea):1 wet cobbles,shakes paw,push-in. 2 awning,finds lantern,nose-touch,hum in. 3 handle in teeth thru puddles,side-track. 4 gust,shields flame with body,rain swells,hum dips. 5 doorstep,lantern blooms,rain eases,curls in glow,pull-back."""

if __name__ == "__main__":
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
