---
name: dig
description: Use when the user wants to understand one subject in depth - "dig into X", "deep dive on X", "help me really understand X", "teach me X from the ground up", "explain X and where to read more" - or asks for a mindmap, the original sources, or a reading path on a topic.
---

# Dig into a subject

A dig leaves the user able to explain the subject, see its shape, and read on from the original sources. Every source in it was opened in this session.

## Process

1. **Pin the subject.** One subject. If the request is broad or ambiguous, take the narrowest reading that fits the user's words and state it in the first line. Ask only when two readings would lead to different sources.
2. **Find the shape.** Search for an overview (an encyclopedia entry, a survey, a hub site) to learn the 4 to 7 parts the subject breaks into. These become the subtopics and the mindmap branches.
3. **Find and open the primary sources.** For the subject and for each subtopic, find the primary source: the paper that introduced it, the spec or standard, the official documentation, the originator's own writing or talk, the primary dataset. Overviews point you to them; follow the citations. Open each one (fetch the page, abstract, or DOI landing page) before you cite it.
4. **Write the dig** in the shape below.
5. **Check before you answer.** Every URL in the dig is in your list of opened pages. Every mindmap branch has its subtopic section, in the same order.

## Sources rule

A source you did not open this session does not go in the dig. Not from memory, not from a search snippet, not a URL inferred from a site's layout.

| Excuse | Do instead |
| --- | --- |
| "I know this paper well" | Fetch its abstract or DOI page. One call. |
| "The publisher page is blocked (403, login, captcha, unreadable PDF)" | Open another copy: arXiv, the author's site, a university repository. Still blocked: open its record at `https://api.crossref.org/works/<DOI>`, link `https://doi.org/<DOI>`, and add "record opened, full text not read". No DOI and no copy: list it under "Could not open" with the reason. |
| "It's a book" | Open the publisher's page or its Open Library page and link that. |
| "The search result showed the URL" | A snippet is not the page. Open it. |
| "Too many sources to open" | Cite fewer. Three opened primaries beat ten guessed ones. |

## Output shape

Fill every section, in this order.

````markdown
# Dig: <subject>

## In one minute
4 or 5 sentences, under 150 words: what it is, how it works, one everyday
analogy or example, why it matters. Define each technical term where it first
appears. Count the words before you move on.

## Map
```mermaid
mindmap
  root((<subject>))
    <Branch 1>
      <leaf>
      <leaf>
    <Branch 2>
      <leaf>
```

## Subtopics
### <Branch 1>
What it is (2-4 sentences). Why it matters. The hard part or a common misconception.
Source: [<title>](<url>) - <kind>
(No opened source for a branch: find one, or merge the branch into another.)

## Primary sources
| Source | Kind | Year | Why read it |
| --- | --- | --- | --- |
Kind is one of: original paper, spec/standard, official docs, originator's talk or essay, primary data.

## Go deeper
Every item is a link you opened.
1. Start here: [<gentlest item: talk, video, book chapter, course>](<url>) - <format, rough time>
2. Then: ...
3. Advanced: ...
At least one item is not a paper.

## Could not open
<sources you wanted but could not open, with the reason; "none" if none>
````

## Mindmap syntax

Mermaid mindmaps nest by indentation. Brackets and parentheses inside a label change the node shape, so keep labels to plain words of 4 or fewer. Write "OR-Set" not "OR-Set (observed-remove)". 4 to 7 branches, at most 3 leaves each.
