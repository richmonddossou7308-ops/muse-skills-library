# Chapter 6: Avatars, Synthetic Voice, Images and Video with AI

## Core Idea
Generated media is produced in **approved phases**, because an error in an early asset (script, character image, first frame) propagates into every later clip, and generation costs credits. The harder questions are not technical: whose face, voice, music and brand may be used, whether the audience is told, and who checks the result before it goes out.

## 6.1 A phased workflow with approvals
- **Principle**: Storyboard -> characters and style -> key frames -> animated clips -> audio and edit. Approve each phase before the next.
- **Moves**:
  - Finalise the script and the images with an inexpensive model; animate only approved images; export the final with the better model.
  - Test with a short clip (a few seconds) before the full piece; run slow clips in parallel once approved.
  - Exploring an editor or interface is usually free; generation is not.
  - A human checks faces, hands, anatomy, lip-sync, text in frames and continuity clip by clip before joining them.
- **Evidence**: Practitioner consensus.
- **Does not hold when**: The piece is a throwaway experiment; skip the ceremony, keep the rights and disclosure rules.

## 6.2 Prompts for clips and images
- **Anatomy**: subject and action, setting or period, one visual style for **all** scenes, voice, music, pacing of cuts, aspect ratio, duration. Opening a prompt with "first-person point of view" sets the camera. Short prompts can be enough; the regeneration panel shows the prompt actually used.
- **Consistency**: repeat the character description in every prompt, or give a **reference image** and then only describe the new scene; use a product image as the first frame; one prompt per sequence keeps a character stable. Extreme parameter settings may hold the character but increase variants: verify across several scenes before approving.
- **Describing then regenerating an image loses unnamed details**; changing one element can change the others. A visual reference beats text for fidelity. Text rendered inside generated images is often wrong: use few words and regenerate, or add text in a design tool.
- **Evidence**: Practitioner. Model-specific syntax belongs in `image-gen-prompts` and `seedance-prompts`.

## 6.3 Avatars and synthetic voice: consent first
- **Principle**: A real person's face or voice is used only with that person's **written consent** (and, where the tool asks, consent recorded on video). This applies to the creator's own clone for a client project, to colleagues, to interviewees and to talent.
- **Do not**: clone or imitate a real third party, a public figure or a celebrity; mix a real person with a famous character; use sports or other brand marks in client work; use real-time face-swap tools to impersonate someone. These are described here only as risks.
- **Disclosure**: Use the platform's "AI-generated" labelling where it exists, and tell the audience where your rules, the platform's rules or local rules require it. Rules differ by country; **check current rules and ask a professional** (this skill gives no legal advice).
- **Craft**: For a personal avatar, record a continuous take (several minutes) in a quiet room, steady camera, natural light, eye contact, exaggerated intonation, no cuts. A personal avatar generally looks more natural than a hurried clone; default avatars are an alternative. Voice cloning has tiers (instant for tests, professional later). Content that is "too perfect" reads as synthetic: keep your own tone and imperfections.
- **Contested**: Whether avatars add value for the viewer or only for the creator. Test with a real audience before building a channel on them.

## 6.4 Rights and sources
- Music, voices, images, characters, other creators' videos and brand marks have owners and terms. A reported case of a channel receiving a copyright strike after using copied tracks, then switching to original material, illustrates the risk.
- For clients use only their material or material you hold rights to. Do not download, reproduce or restyle another creator's posts; adapt the **structure**, not the text or footage. Check terms for downloaders and music libraries. Check the licence of video-from-code tools for team size (free for individuals and small teams in some licences; larger teams need a licence).
- Customer testimonials in video or graphics must come from **real, consenting** customers and real reviews; never invent them (ch08).

## 6.5 Images for articles and social
- Use prompt variations with a consistent style (same camera and lens language) and a fixed aspect ratio; download in batch; convert to a compressed web format at a quality where the difference is not visible; resize to display size; use descriptive file names; write alt text that **describes what is shown**, not a keyword list.
- Use real photographs for products, premises and team; generated images are for illustration. Generating real people or a client's real products without consent, and without saying they are generated, is a risk.
- Fine-tuning a small adapter on a subject needs consent, a few to a few dozen varied photos and a unique trigger word; the quoted settings and costs are tool-specific snapshots.
- A seed value in the generator's preview data allows reproducing an image.

## 6.6 Layout, captions and formats
- In vertical formats keep text away from the top, bottom and sides where the interface covers it; titles vanish after a few seconds; captions follow the generated voice and must not cover the face; check the phone preview.
- Export a high-quality PNG and compare against the preview, which may look better than the file; check fonts and logos. Do not accept an output without a visual check in the editor.

## 6.7 Video built from code or HTML
- Recurring formats: animated explainer, product launch from a site, testimonials from real reviews, edited talking video with aligned captions, infographic from data. Save the prompts as skills.
- **Method**: storyboard approved before the render; iterate with preview screenshots; minimum score on verifiable criteria; clean the recording text (trim pauses) before aligning captions; start with short clips, one at a time; weak for long pieces with many errors.
- **Fact-check before render**: a reported case showed a private repository included in a generated video by mistake. Review for leaks.

## 6.8 Slides and sites from prompts
- Slide generators work from sources: constrain them to concepts present in the sources, adapt colours to the brand and check data against the sources. Site prototypes from a prompt are drafts: check the phone view, prefer real screenshots over generated images, do not skip usability work, and export a reviewable format for client proposals. Details: `presentation-design`, `ux-ui-expert`.

## 6.9 Cost and time
- Prices vary strongly with duration and resolution; estimate credits before quoting a client; do not generate all clips before the script is approved; account for the human review time. Quoted prices and times in the field are promotional snapshots (**Unverified**).

## 6.10 Provenance and deepfake hygiene
- Keep original files and metadata of your own media. Content provenance (watermarks, signed metadata, registries) is an emerging approach; detection of inconsistencies helps but is not conclusive. For scams using cloned voices: agree a code word with family or team, verify through a known channel, treat urgency as a warning sign.

## Common Mistakes
- Animating before the script and key images are approved.
- Cloning a face or voice without written consent.
- Using a generator's temporary URL as the final media address.
- Alt text full of unrelated keywords.
- Letting text rendered by the model go out unchecked.
- Quoting a client a cost without estimating credits and review time.

## Checklist
- [ ] Phases approved: script, character images, key frames, clips, edit
- [ ] Written consent for every real face and voice; third parties and brands excluded
- [ ] AI labelling and disclosure rules checked for platform and country
- [ ] Music, images, fonts and sources have rights
- [ ] Safe zones and captions checked on a phone
- [ ] Final export compared against the preview
- [ ] Alt text describes the image

## Connects To
- ch04 (approval gates), ch05 (async generation), ch07 (consent, data), ch08 (rights and claims).
- `image-gen-prompts`, `seedance-prompts` for model prompts; `video-editor`, `filmcraft-expert` for editing craft; `creative-director`, `art-director`, `graphic-designer` for concept and visual direction; `presentation-design` for decks; `social-algorithm` for formats and retention.
