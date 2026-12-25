# defaults for a blog, override them in the pelicanconf.py after importing this file
DIRECT_TEMPLATES = ('index', 'tags', 'categories', 'archives', 'search', '404')

# True: portfolio on a single page, shows PUBLICATIONS, PREPRINTS and EVENTS
# False: blog with categories, tags, archive and search
SINGLE_PAGE = False

# the strings in the templates are english, even if this is not the DEFAULT_LANG
I18N_TEMPLATES_LANG = 'en'

TIMELINE_CATEGORIES = {
    "work": ("Work", "fa-handshake", "Contracts for research focused jobs."),
    "visit": ("Research visit", "fa-handshake", "Visiting a research facility for at least one month."),
    "graduation": ("Graduation", "fa-graduation-cap", "Graduation with an academic degree."),
    "conference": ("Conference", "fa-comments", "International conferences with parallel sessions."),
    "workshop": ("Workshop", "fa-comments", "Small conferences without parallel sessions."),
    "summerschool": ("Summer school", "fa-chalkboard", "Participant of a summer school."),
    "teaching": ("Teaching", "fa-chalkboard-teacher", "Any kind of teaching at a university."),
    "prize": ("Prize", "fa-trophy", "Prizes and stipends."),
    "media": ("Media", "fa-broadcast-tower", "Mentions in media."),
    "organization": ("Organization", "fa-sitemap", "Organizing events."),
}

TEACHING_TYPES = {
    "labcourse": "Lab course",
    "tutorial": "Tutorial",
    "guestlecture": "Guest lecture",
    "lecture": "Lecture",
    "supervision_bachelor": "Co-supervision Bachelor thesis",
    "supervision_master": "Co-supervision Master thesis",
}

from datetime import datetime
NOW = datetime.now()
