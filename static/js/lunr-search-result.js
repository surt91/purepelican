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

    const link = create_element("a", "", doc["title"]);
    link.href = doc["url"];
    const title = create_element("h4");
    title.append(link);

    const item = create_element("div", "lunr-search-result-item");
    item.append(
      title,
      create_element("p", "lunr-search-result-item-body", doc["text"].substring(0, 280) + "...")
    );
    resultRoot.append(item);
  });
}

const searchTerm = new URLSearchParams(window.location.search).get("q");
if (searchTerm) {
  lunr_search(searchTerm);
}
