# encoding=utf-8
"""in response to https://community.notepad-plus-plus.org/topic/27611/

This will prompt you for a search string (you can just hit enter/OK to use the previous search)
It will do the magic, and select the next occurrence:
    if there is no selection, then the search will start from the current caret (typing) position
    if there is a selection, then the search will start from the end of the current selection (so it won't re-find)
    !! THIS WILL NOT DO "IN SELECTION"-style SEARCHING !!
    !! THIS WILL NOT WRAP AROUND !!

INSTALLATION INSTRUCTIONS:
- Follow https://community.notepad-plus-plus.org/topic/23039/faq-how-to-install-and-run-a-script-in-pythonscript
- Create a new script (per the FAQ) SearchIgnoreAccents.py (or whatever you want to name it), and paste in this script
- Add a keyboard shortcut, per the FAQ

"""
from Npp import notepad, editor
import re
import unicodedata
import weakref

try:
    editor4
except NameError:
    editor4 = notepad.createScintilla()

class SearchIgnoreAccents():

    def __init__(self):
        self.strKeepSimpleSearch = ""

    def go(self):
        thisSearchString = notepad.prompt("String to search for:", "Search Ignoring Accents Script", self.strKeepSimpleSearch)
        self.strKeepSimpleSearch = thisSearchString

        #def strip_accents(text):
        #    normalized = unicodedata.normalize('NFD', text)
        #    return "".join(c for c in normalized if unicodedata.category(c) != 'Mn')
        #
        #strNormalized = strip_accents(self.strKeepSimpleSearch)
        #strBoostSearch = re.sub(r'(.)', r'(?=[[=\1=]])\\X', strNormalized)
        # console.write(f"search = <<{thisSearchString}>> becomes <<{strNormalized}>> becomes <<{strBoostSearch}>>\n")

        editor4.setText(self.strKeepSimpleSearch)
        editor4.rereplace(r'(?=\X)(.)|(?!\X).', r'(?1\(\?=[[=$1=]]\)\\X)')
        strBoostSearch = editor4.getText()
        editor4.setText("")
        #console.write(f"search = <<{thisSearchString}>> becomes <<{strBoostSearch}>> via hidden scintilla\n")

        def match_found(m):
            #console.write(f"boost => {m.span(0)}\n")
            p1, p2 = m.span(0)
            editor.setSelection(p1, p2)
            editor.scrollRange(p1, p2)

        pStartSearch = max([editor.getSelectionStart(), editor.getSelectionEnd()])
        #console.write(f"start search at {pStartSearch}\n")
        editor.research(strBoostSearch, match_found, re.NOFLAG, pStartSearch, -1, 1)

try:
    siaSingleton
except NameError:
    siaSingleton = SearchIgnoreAccents()

siaSingleton.go()

"""
I know Rene.
Unfortunately, Réne likes changing the accents in their name.
Sometimes, Reñe likes to be Reǹè instead.
Rëņê can be annoying.
"""
