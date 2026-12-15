# Music model reference

What each AI music model expects, as retrieved from the Vocaler skill page (checked 7 Dec 2026). Models change often: if the user's model or version is not here, say so and fall back to a model-neutral format.

| Provider | Current model | Input |
| --- | --- | --- |
| Suno | v6 | Three boxes: Style, Lyrics, Exclude (plus a title). |
| Udio | v2 | A prompt (topic or free text plus genres and tags) and a lyrics box; Manual Mode takes exact tags only, with no automatic refinement. |
| Google Flow Music | Lyria 3.5 | One natural-language prompt: genre and era, mood, instruments, tempo and groove, vocal style and language, then lyrics after 'Lyrics:'. |
| ACE Studio | ACE Music v1 | ACE Music: a text prompt, your own lyrics, a melody (MIDI file, on-screen keyboard or humming) or an image; two songs per generation. |
| Mureka | V9.5 | A style description (comma-separated genres, moods, vocals), lyrics, a vocal gender, and optionally a reference track, a voice or a melody motif. |
| ElevenLabs | music_v2_5 | A simple prompt, or a composition plan: a list of sections, each with a duration, styles to include, styles to avoid and lyrics. |
| MiniMax | Music 3 | A music description and lyrics. |
| YuE2 | YuE2 | A style text (genre, instruments, vocal character, language, tempo) and lyrics with section tags. |

Notes retrieved with the skill:

- Fit the length to the model: a 30-second Lyria 3 Clip or YuE2 default holds about one verse and one chorus.
- Leave model-specific tag formatting to ai-song-formatter; write plain [Verse] / [Chorus] labels here.
- If the language isn't one the model sings, say so before writing.
- If the requested lyrics exceed a single clip or input field, propose splitting at section boundaries or show a shorter cut and identify what it omits. Preserve lines the user has fixed.
- Voice cloning or a reference voice: only the user's own voice, or a voice they have explicit consent to use. Never clone a third party's voice without consent.
