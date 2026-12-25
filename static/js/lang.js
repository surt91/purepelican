init_language(document.documentElement.lang);

let lbtns = document.getElementsByClassName("language-button");
for(var i=0; i < lbtns.length; i++) {
    let lang = lbtns[i].dataset.lang;
    lbtns[i].addEventListener('click', x => switch_language(lang));
}

// https://stackoverflow.com/a/16427747/1698412
function lsTest(){
    var test = 'test';
    try {
        localStorage.setItem(test, test);
        localStorage.removeItem(test);
        return true;
    } catch(e) {
        return false;
    }
}

function init_language(current) {
    // the default language is english, we will only guess an alternative, if
    // we are on the root, i.e., english version
    if(current != "en") {
        return;
    }

    // only the landing page has a counterpart in every language,
    // e.g., the 404 page should stay where it is
    if(window.location.pathname != "/" && window.location.pathname != "/index.html") {
        return;
    }

    // if local storage is not available, just do nothing
    // otherwise the visitor could never switch back to english
    if (!lsTest()) {
        return;
    }

    var lang = localStorage.getItem("language");

    // do we need to change the language?
    if (lang == current) {
        return;
    }

    if (lang === null) {
        // nothing known saved, guess language
        lang = (navigator.language || "").substring(0, 2).toLowerCase();
    }

    // only switch to languages, which do exist, i.e., which have a button
    for (let button of document.getElementsByClassName("language-button")) {
        if (button.dataset.lang == lang) {
            window.location.replace("/" + lang + "/");
        }
    }
}

function switch_language(lang) {
    if (lsTest()) {
        localStorage.setItem("language", lang);
    }
}
