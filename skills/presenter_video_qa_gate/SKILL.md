# Presenter Video QA Gate

## Lock the source before generating

- Remove the background from the source photo before generation and check the cut-out edges at full size.

- Use the same cut-out source image for every clip of the same presenter so identity does not drift between clips.

- Compare the first generated clip against the source photo for face, hair, outfit and framing before generating the rest.

- Regenerate from the source when identity is wrong. Do not patch, crop or darken a wrong clip and present it as fixed.

## Prove the sync level before full production

- State which sync level the chosen tool can reach before building. Segment timing is not phoneme level lip sync.

- Produce one short extract first when exact mouth sync is an acceptance condition. Get the user to approve that extract before generating the full video.

- Name any blur or artefacts around the mouth in the extract plainly. Do not deliver a low resolution mouth render as a final sync result.

- When true lip sync needs a paid plan that is unavailable, say so before production and offer the closest agreed route such as voice off over motion design.

## Check every clip frame by frame

- Extract frames across the whole timeline and view them as a contact sheet before delivery. Check the start of every clip for background flashes and stray colour.

- Check that every on-screen text block sits inside its panel and stays readable at phone size.

- Check that no card, badge or presenter element covers writing or the face at any point.

- Watch muted for mouth movement, gesture and artefacts. Listen separately for voice naturalness, names, prices and pronunciation.

- Score identity, mouth, hands, text and sound per segment. Treat a wrong face, covered text or unreadable mouth as a blocking defect.

## Deliver only what passed

- Never resend a version the user already rejected. Build the correction as a new version from the locked source.

- Report only the checks you actually ran, with measured duration, dimensions, file size and loudness for the final file.

- State remaining reserves plainly, such as weaker sync on a reused segment or a visible tool mark that needs cropping.

- Pair the delivered file with a direct downloadable link and state its expiry when you know it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Approve one short presenter extract before a full rebuild when identity or sync is the risk.

- Use voice off over full motion design when the user accepts it and true lip sync is blocked.

- Keep the frame checks and defect list with each version so a later correction does not reintroduce a fixed defect.
