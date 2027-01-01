# Codebook

One row in `data/all_documents.csv`, and in the sheet *All documents* of the workbook, is one document. The columns are listed in the order in which they appear, and columns that work the same way are listed together.

Travis Gilly designed the study, its questions, and its coding rules. Claude, an AI model made by Anthropic, carried it out: it ran the searches, read the documents, and assigned the codes under those rules. Travis Gilly then checked the work.

| Column | What it means | Values |
|---|---|---|
| ID | D01 to D67 are the documents in the log, the ones that the history in the paper rests on, numbered as in the paper. R is a research paper and N is a news story that are not in that group. The ID never changes, whatever the sort. Numbers are missing from the R and N runs where a document already has a D number. |   |
| Date | Day the document came out, or the month when no day is given. A page with no date says undated. A research paper has the date it first appeared, which for six of them is the year before the year of the journal issue. | YYYY-MM-DD or YYYY-MM |
| Kind of document | What sort of document it is. | news story or broadcast; research paper; company; support group; professional or public body; lawyer, litigant, or court; legislator, agency, or campaign group; organization for people with mental illness |
| Who published it | The outlet, the authors, or the organization. Four entries are another name for an outlet that has an entry of its own, and the paper does not count them again: Yahoo Health and Yahoo Tech with Yahoo, Time Magazine with Time, and SMH.com.au with The Sydney Morning Herald. Separate editions, such as The Mirror US, count as their own. |   |
| Title; Link | The title or headline as published, or a short description when there is none, and where to find it. Three stories have no link, because their site could not be opened and only the headline was seen. |   |
| How it was read | How much of the document could be seen. Each one is coded from the part that could be seen. For a video or a radio story, start to finish means that its captions or a transcript of its sound were read whole. | start to finish; opening only; headline and first line only; headline only; abstract only; first page only; the published full text, in passages |
| Uses the term | Whether it uses AI psychosis or a close form, such as ChatGPT psychosis or AI-induced psychosis. A reference list, a list of keywords, a topic label, a link to another story, and a web address do not count. For a document seen only in part, this covers the part that could be seen. | yes; no |
| Who is at risk | Mainly vulnerable people: the risk is placed on people with an earlier condition, a predisposition, or another vulnerability, and healthy people are at most an exception or an open question. Both vulnerable people and others: it names both groups. Anyone, or only people with no history: it says the risk reaches people in general, or describes only people without a history, and never says that a history or a predisposition makes it greater. Young people: it is about the young. Not stated: it does not say. A story about one person takes the code that fits that person, unless the story says more. | mainly vulnerable people; both vulnerable people and others; anyone, or only people with no history; young people; not stated. Empty for insults and loose labels |
| What the risk code rests on | Whether the code comes from something the document says about people in general, from the story of one or more particular people, or from passages on both groups. A story about one person shows whom that story is about, and it does not say who is at risk in general. | a statement about people; the story of one or more particular people; names both groups |
| Words the code rests on | Up to 14 words copied from the document that the code for who is at risk rests on. | Empty when nothing is stated |
| Link that highlights the words | The document's own address with the quoted words added to it, so that opening the link scrolls to those words and marks them on the page. The two other link columns work the same way. Empty where the words came from a PDF or a recording. |   |
| Second passage; Link that highlights the second passage | For documents that name both groups, up to 14 words on the other group. Empty when the first passage covers both. |   |
| Brings in people with no history | Whether it says that somebody had no history of mental illness, or that the problem can reach anyone, or healthy or ordinary people. Asked on its own, apart from who is at risk, so a document that places the risk mainly on vulnerable people can still be a yes. A document that brings such people in only to ask about them, to doubt it, or to deny it has an answer of its own. A man whose psychosis came from bromide poisoning is not counted (R001). Empty for insults and loose labels. | yes, it says that someone had none; yes, it says anyone, or healthy or ordinary people; only as a question, a doubt, or a denial; no; not in the part that could be read |
| Words on people with no history; Link that highlights the words on people with no history | Up to 14 words that the answer rests on, and the link that marks them. | Empty when the answer is no |
| Does the highlight work | Whether the quoted words are on the page that the link opens. | yes; yes, for a reader who is signed in; not confirmed, because the page would not open; no, with the reason |
| Names HLP or Brisson; Names Brooks | Whether the document names The Human Line Project or Etienne Brisson, or Allan Brooks. For a document seen only in part, this covers the part that could be seen. A paper's reference list does not count. | yes; no |
| Tie to an AI company, HLP, or a chatbot lawsuit | A tie on public record no later than the document. For news, a contract with an AI company or a lawsuit against one by the outlet's owner, from Press Gazette's list of December 17, 2026, under the date when it reported each one. For research, what the paper or its PubMed record states. None found means only that. | AI company; HLP; lawsuit; none found |
| What the tie is | The contract, the lawsuit, the post, or the funding, with its date where there is one. |   |
| Does it say so | Whether the document tells its reader about the tie. Empty when there is no tie, or when the part that could be seen stops before the place where a line would go. | yes; partly; no |
| Other interests on record | Anything else a document or its record declares, such as fees from drug companies. |   |
| Use of the word | About illness, or used on people whom nobody describes as ill. The second kind is counted apart. | about illness; the term used as an insult, a joke, a boast, or a loose label |
| Psychosis or psychotic in the headline | For news stories, whether the headline has either word. | yes; no |
| In the news count; In the research count; In the log | Which of the three sets the document belongs to. A document can be in two. | yes; no |
| Publication or owner | For news stories, who owns the outlet, where that was looked up. For research papers, the journal or server. |   |
| Owner had a contract with OpenAI that day; Owner was suing OpenAI that day | For news stories, from the same Press Gazette list. | yes; no |
| Quarter | The quarter of the year that the date falls in, for sorting. | 2025 Q3, for example |
| Note | Anything a reader should know about that row. |   |

## The stories that name Allan Brooks after he sued OpenAI

`data/brooks_after_he_sued.csv` has the 23 news stories that name him and are dated November 6, 2025, or later. He sued that day.

| Column | What it means |
|---|---|
| Says he is suing OpenAI | Whether the story tells readers that Allan Brooks has a lawsuit against OpenAI. The sheet has every news story found that names him, is dated November 6, 2025, or later, and he sued that day. |
| Says he has a part in HLP | Whether the story says that he belongs to, works for, helped found, or helps run The Human Line Project or its support group. |
| Says HLP pays him | Whether the story says that the work is paid. |
| Says he has a hand in who joins | Whether the story says that he screens or sorts new members. |
| Says he is an officer | Whether the story says that he is an officer of HLP. The filing that names him as its secretary dates from April 8, 2026. |
| What it says of his part in HLP | In a few words, not a quotation. |

## Weekly searches

`data/weekly_searches.csv` has 104 weeks of Google searches for *AI psychosis*, worldwide, read from Google Trends on December 26, 2026. How often people searched Google for AI psychosis that week, worldwide. 100 is the busiest week in the period. Google works from a sample, so a repeat can differ by a point or two.

## The questions asked of the log

`data/log.csv` has the 67 documents with these questions asked of each: how it uses the term *AI psychosis*, whom it places at risk, whom it credits with the term, what the author or publisher had at stake on public record, and whether the document says so. *Supporting words* has the words that a code rests on, and *Where to find them* says where they are.

## The research papers

`data/research_papers_checked.csv` has all 348 papers that were looked at, including the ones left out, each with the reason. A paper is in the count if it is in PubMed or on arXiv, was written by researchers or clinicians, appeared in August 2023 or later, and says that using a chatbot can start, feed, or worsen delusions, psychosis, or mania in the user, or tests how chatbots answer users who show them. Papers were judged on their abstracts. One that PubMed lists with no abstract, or with a single line, was judged on its text if its title left any doubt.
