// The search term comes from the URL and the documents are plain text, therefore
// everything is inserted as text and never interpreted as HTML.
function create_element(tag, className, text) {
  const element = document.createElement(tag);
  if (className) {
    element.className = className;
  }
  if (text) {
    element.textContent = text;
  }
  return element;
}

const SNIPPET_LENGTH = 280;
// how much text to show in front of the first match
const SNIPPET_LEAD = 60;

// positions of all matches in a field, sorted and without the surrounding
// punctuation, which lunr counts as part of the word
function match_positions(result, field, text) {
  const positions = [];
  Object.values(result.matchData.metadata).forEach(function (fields) {
    if (!fields[field]) {
      return;
    }
    fields[field].position.forEach(function ([start, length]) {
      const word = text.substr(start, length);
      const core = word.replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}]+$/gu, "");
      if (core) {
        const offset = word.indexOf(core);
        positions.push([start + offset, start + offset + core.length]);
      }
    });
  });
  return positions.sort((a, b) => a[0] - b[0]);
}

// append text[from, to) to the element and mark the matches
function append_marked(element, text, positions, from, to) {
  let end = from;
  positions.forEach(function ([start, stop]) {
    // the same word can be matched by multiple terms
    if (start < end || stop > to) {
      return;
    }
    element.append(text.substring(end, start), create_element("mark", "", text.substring(start, stop)));
    end = stop;
  });
  element.append(text.substring(end, to));
}

// the part of the text which contains the most matches
function create_snippet(text, positions) {
  let from = 0;
  let most = 0;
  positions.forEach(function ([start]) {
    const candidate = Math.max(0, start - SNIPPET_LEAD);
    const count = positions.filter(([s, e]) => s >= start && e <= candidate + SNIPPET_LENGTH).length;
    if (count > most) {
      most = count;
      from = candidate;
    }
  });
  let to = Math.min(text.length, from + SNIPPET_LENGTH);

  // do not cut words
  if (from > 0) {
    from = text.indexOf(" ", from) + 1;
  }
  if (to < text.length) {
    to = Math.max(text.lastIndexOf(" ", to), from);
  }

  const snippet = create_element("p", "lunr-search-result-item-body");
  snippet.append(from > 0 ? "… " : "");
  append_marked(snippet, text, positions, from, to);
  snippet.append(to < text.length ? " …" : "");
  return snippet;
}

function show_empty_search() {
  document.getElementById("lunr-search-result-heading").append(create_element("h1", "", search_title_str));
  document.getElementById("lunr-search-result").append(create_element("p", "lunr-result-fail", search_hint_str));
  document.getElementById("search-page-input").focus();
}

function lunr_search(term) {
  if (typeof tipuesearch === "undefined") {
    console.error("Tipue search plugin is required");
    return;
  }

  const documents = tipuesearch["pages"];

  const idx = lunr(function () {
    this.ref("id");
    this.field("title");
    this.field("url");
    this.field("text", { boost: 10 });
    this.field("tags");
    this.use(lunr.multiLanguage("en", "de"));
    // needed to show and mark the matches
    this.metadataWhitelist = ["position"];

    documents.forEach(function (doc, i) {
      doc["id"] = i;
      this.add(doc);
    }, this);
  });

  const heading = create_element("h1", "", result_title_str + " ");
  heading.append(create_element("span", "lunr-search-term", term));
  document.getElementById("lunr-search-result-heading").append(heading);

  let results;
  try {
    results = idx.search(term);
  } catch (e) {
    // the term is not a valid lunr query, e.g., "foo:bar", search for the plain words
    const words = term.replace(/[:~^+*-]/g, " ").trim();
    // an empty query would match everything
    results = words ? idx.search(words) : [];
  }

  const resultRoot = document.getElementById("lunr-search-result");
  if (results.length === 0) {
    const failure = create_element("p", "lunr-result-fail", fail_str + " ");
    failure.append(create_element("span", "lunr-search-term", term));
    resultRoot.append(failure);
    return;
  }

  results.forEach(function (result) {
    const doc = documents[result["ref"]];

    const link = create_element("a");
    append_marked(link, doc["title"], match_positions(result, "title", doc["title"]), 0, doc["title"].length);
    link.href = doc["url"];
    const title = create_element("h4");
    title.append(link);

    const item = create_element("div", "lunr-search-result-item");
    item.append(
      title,
      create_snippet(doc["text"], match_positions(result, "text", doc["text"]))
    );
    resultRoot.append(item);
  });
}

const searchTerm = (new URLSearchParams(window.location.search).get("q") || "").trim();
if (searchTerm) {
  document.getElementById("search-page-input").value = searchTerm;
  lunr_search(searchTerm);
} else {
  show_empty_search();
}
