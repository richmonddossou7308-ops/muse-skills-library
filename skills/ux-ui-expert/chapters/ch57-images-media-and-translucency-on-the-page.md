# Chapter 57: Images, Media and Translucency on the Page

## Purpose
Earlier chapters cover contrast on translucent surfaces (ch35, ch43), real content over placeholders (ch42) and informative images in markup (ch43.6). This chapter adds the visual-asset decisions that remain on a page: which images deserve space, how an image fills its box, how to make a surface translucent without fading its text, and how to present video. Rules about CSS behaviour are primary-source; the rules about attention are orientation only.

## 57.1 Images that carry information
**Principle.** Visitors tend to look at images that carry information and to skip decorative ones. Real photos over stock imagery: see ch49.1; here the focus is the product in use and the real interface, which tend to be looked at more than generic stock pictures.
**How it works.** An image answers a question the visitor already has (what does it look like, how does it work, who is behind it). A picture that answers none is filler, and filler also competes with the content around it.
**Moves.**
- Show the product in use, the real interface for software, and real faces for personal services.
- Make an enlargement clearly larger than its thumbnail; usability studies suggest at least twice the size, as orientation only.
- Do not put essential text inside an image: it cannot be resized, translated or read by assistive technology. Write alt text for each informative image (ch43.6).
- Keep decorative images few and let them sit behind or beside content, not between the visitor and the action (ch42, ch56).
**Evidence.** vendor-benchmark (a few usability studies; treat the figures as orientation, not a rule).
**Trade-off.** Real photography costs more to produce than stock and must be kept current.
**Risk.** A real photo that is poorly lit or cropped can read worse than a clean illustration; judge the result, not the category.
**Does not hold when.** The image is purely decorative: see ch43.6 (empty alternative, no meaning).

## 57.2 Cover and contain: how an image fills its box
**Principle.** An image placed in a box of a different shape has to be either cropped or letterboxed. Cover fills the box and keeps the image ratio, possibly cropping edges; contain shows the whole image, possibly leaving empty areas.
**How it works.** The two keywords choose which loss is acceptable: lost edges or lost fill. The position of the focal point decides what survives a crop.
**Moves.**
- Use cover, centred, for hero and card images where cropping is acceptable; keep the subject away from the edges so a crop at another screen width does not cut it.
- Use contain when the whole image must stay visible (a product on a plain background, a logo, a chart, a document) and set a background colour as a fallback for the empty areas.
- Check each image at the narrowest and widest layout you support, not only at the design width (ch43.5, ch53).
**Evidence.** primary-source (standard behaviour of the two keywords).
**Trade-off.** Cover can hide part of the subject; contain can leave bars that look unfinished.
**Does not hold when.** The image must show every pixel in a fixed ratio (a map, a screenshot with text); then size the box to the image instead.

## 57.3 Transparency in a colour versus opacity on an element
**Principle.** Transparency set inside a colour affects only that colour, while opacity applied to an element makes the whole element, including its text and children, transparent.
**How it works.** A translucent background needs a colour with an alpha channel. Opacity on the container fades everything inside it, so the text loses contrast together with the fill.
**Moves.**
- For a translucent panel behind fully opaque text, set the alpha channel in the background colour, not the opacity of the element.
- Use element opacity only when the whole element should fade (a disabled state, a fade-in).
- After making a surface translucent, measure text contrast against the weakest area behind it (ch35 on translucent surfaces, ch43 on measuring the weakest part), and add blur, a tint or a scrim where it fails.
**Evidence.** primary-source (standard behaviour of colour alpha and opacity).
**Trade-off.** Alpha backgrounds depend on what sits behind them, so contrast can change with content or scroll position.
**Does not hold when.** The effect is a deliberate whole-element fade; then opacity is the right tool.

## 57.4 Video comes with text
**Principle.** A video on a page works better when text accompanies it, because people hesitate to click on something whose content they cannot judge.
**How it works.** A visitor scanning the page decides in a moment whether the video is worth the time. Text answers that question before the click.
**Moves.**
- Next to any video give a short written description, a preview frame that shows the product in use or the result, and the duration.
- Prefer a video that shows the product in use or the outcome over a generic brand film.
- Keep the page useful without playing the video: the key facts are also in text (ch43 on text alternatives, ch42 on above the fold).
**Evidence.** vendor-benchmark (orientation only).
**Trade-off.** More text near the video competes with it for attention on a small screen.
**Does not hold when.** The video is the whole point of the page (a trailer page); even then a title and duration help.

## Checklist
- [ ] Each image answers a question; real people, product in use or real interface where possible.
- [ ] Enlargements clearly bigger than thumbnails; no essential text inside images; alt text written.
- [ ] Cover for atmosphere, contain for content that must stay whole, with a fallback background colour.
- [ ] Focal point checked at the narrowest and widest layout.
- [ ] Translucent backgrounds use colour alpha, not element opacity; contrast measured after.
- [ ] Every video has a description, a preview frame and a duration.

## Connects To
ch35 (translucent surfaces), ch42 (real content, above the fold), ch43 (contrast, markup meaning), ch49 and ch56 (product cards and thumbnails), ch53 (responsive checks).
