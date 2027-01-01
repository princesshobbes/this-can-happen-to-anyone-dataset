# This Can Happen to Anyone: the data

The data behind the working paper *"This Can Happen to Anyone": Who Carried the Term AI Psychosis, and What Each Carrier Had at Stake* (Travis Gilly, Real Safety AI Foundation, 2027).

It is one table of 682 public documents about chatbots and delusions, psychosis, or mania. Each document has one row, and all of them are coded with the same rules. The paper uses it to trace where the term *AI psychosis* came from, who made it popular, and how a question about vulnerable people became the claim that it can happen to anyone. The table says whom each document places at risk, whether it brings in people with no history of mental illness, the words that both answers rest on, whether it uses the term *AI psychosis*, whether it names The Human Line Project (HLP) or its people, what tie to an AI company, to HLP, or to a chatbot lawsuit is on public record, and whether the document says so. Links in the table open the source and mark those words on the page wherever the page allows it, so any code can be checked against the document itself.

## Start with the workbook

`This_Can_Happen_to_Anyone_data.xlsx` has everything. Open the sheet *All documents* and use the arrows in the top row to sort or filter. The sheet *Main numbers* works out the paper's counts from that table with live formulas, so a changed code changes the count.

The same tables are in `data/` as plain CSV files.

## What is in it

| Set | Documents | What it is for |
|---|---|---|
| Research papers | 120 | Every paper found in PubMed and on arXiv that met the rule for the count |
| News stories | 521 | Every story found through Google's news feed that met the rule: 470 about illness, 447 of them read or heard whole, and 51 that use the word on people nobody describes as ill |
| Log | 67 | The documents that the history in the paper rests on: 31 from the two sets above, and 36 more, such as lawsuits, testimony, company statements, and organizations' web pages. It shows who said what, and when. The other two sets show how common a view is |

Thirty-one documents belong to two sets, and five more were read and left out of the counts, with the reason in the note. That is why the total is 682.

## Files

| Path | Contents |
|---|---|
| `This_Can_Happen_to_Anyone_data.xlsx` | The workbook, with all the tables below, the main numbers, and the codebook |
| `CODEBOOK.md` | What each column means and the rule for each code |
| `data/all_documents.csv` | One row for each document |
| `data/log.csv` | The 67 documents that the paper cites as D01 to D67, with the questions asked of them |
| `data/research_papers_checked.csv` | All 348 papers that were looked at, with the reason for each one left out |
| `data/hlp_counts.csv` | How many cases of psychosis HLP and its founder have reported, by date and place |
| `data/brooks_after_he_sued.csv` | What 23 news stories told readers about Allan Brooks after he sued OpenAI: the lawsuit, and his part in HLP |
| `data/weekly_searches.csv` | Google searches for *AI psychosis*, week by week, from Google Trends |
| `data/people.csv` | The 19 people described in the log's press documents |
| `data/owners_and_ai_companies.csv` | The contracts and lawsuits used for the news outlets |
| `data/searches.csv` | The words searched and the dates covered |
| `data/codebook.csv` | The codebook as a table |
| `scripts/tally.py` | Rebuilds the paper's counts from the files in `data/` |
| `LICENSE`, `scripts/LICENSE` | The license for the data, and the one for the code |

## Who did what

Travis Gilly designed the study, its questions, and its coding rules. Claude, an AI model made by Anthropic, carried it out: it ran the searches, read the documents, and assigned the codes under those rules. Travis Gilly then checked the work.

## How the outlets are counted

The 470 stories about illness carry 216 names in the column *Who published it*. The paper counts 212 outlets, because four of those names belong to an outlet that is already on the list: Yahoo Health and Yahoo Tech are Yahoo, Time Magazine is Time, and SMH.com.au is The Sydney Morning Herald. Separate editions, such as The Mirror US, Mashable SEA, and WIRED Middle East, count as their own. The entries are left as the stories carry them, and `scripts/tally.py` does the merging.

## Rebuild the paper's counts

```
python scripts/tally.py
```

It needs Python 3 and nothing else.

## What the data are, and what they are not

- The codes say what a document says. They do not show how the risk is really spread among people who use chatbots, and none of them is a diagnosis.
- Each row gives the words that a code rests on, and `CODEBOOK.md` has the rules.
- A tie is a fact on a public record. It does not show that it changed what anybody said, and *none found* means only that.
- A story about one person shows whom that story is about. It does not say who is at risk in general. The column *What the risk code rests on* keeps the two kinds apart.
- 645 of the 682 documents were read or heard whole. Of the rest, 24 are news stories that could be seen only in part, and the note in each row says why. Another 13 are research papers of which only an abstract, a first page, or a passage could be seen. Each row says how much could be seen, and the code rests on that part.
- The highlighted links work for 477 documents. For 61 the page would not open to check them, for two it shows only a preview of the paper, and for 17 the words are in a PDF or a recording. Five more work for a reader who is signed in to The Wall Street Journal. The column *Does the highlight work* says which.

## Privacy

Nobody described in a news story is named in the notes, in the quoted passages, or in the list of people, apart from Etienne Brisson, who founded HLP and speaks for it in public, and Allan Brooks, who speaks in public as one of its officers and as a plaintiff. Where a quoted passage began with a name, the name was left off and the rest is word for word. Headlines, titles, and web addresses are given as they were published, so some of them have names in them, and so do the pages that the links open. Authors are named because their papers and statements are the sources. Everything here was already public.

## Corrections

Corrections are welcome. Write to the author at t.gilly@ai-literacy-labs.org, or open an issue with the document's ID. Fixes are noted here.

## Citation

Gilly, T. (2027). *This can happen to anyone: The data* [Data set]. GitHub. https://github.com/princesshobbes/this-can-happen-to-anyone-dataset

## License

The data, the workbook, and the codebook are licensed under the Creative Commons Attribution 4.0 International License (see `LICENSE`). You may share and adapt them for any purpose if you give credit and say what you changed. The code in `scripts/` is licensed under the MIT License (see `scripts/LICENSE`).

The titles, and the short passages in the columns *Words the code rests on*, *Second passage*, *Words on people with no history*, and *Supporting words*, are quoted from the documents they describe. They belong to their own publishers and authors, and the license does not cover them.

## Contact

Travis Gilly, Real Safety AI Foundation. t.gilly@ai-literacy-labs.org
