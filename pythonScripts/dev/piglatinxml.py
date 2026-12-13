# encoding=utf-8
"""take the current selection,
and do Notepad++'s piglatin.xml dialect transformation on it
"""
from Npp import editor, notepad, MENUCOMMAND
import re

def pigify(s):
    if len(s)<1:
        return s
    if s == "Notepad++":
        return s
    if s[0] in ['a','e','i','o','u','y','A','E','I','O','U','Y']:
        return s+"yay"
    m = re.search(r"(?i)([^aeiouy]+)(\w+('ve|'t|'s|\x28s\x29)*)", s)
    cluster, rest = m.group(1,2)
    #console.write(f"c:<{cluster}> r:<{rest}>\n")
    if cluster[0].isupper():
        #console.write(f"swapping case: c:<{cluster}> r:<{rest}>\n")
        cluster = cluster[0].lower() + cluster[1:]
        rest = rest[0].upper() + rest[1:]
        #console.write(f"...          : c:<{cluster}> r:<{rest}>\n")
    s = rest + cluster + "ay"
    return s

#editor.beginUndoAction()
s = pigify(editor.getSelText())
editor.replaceSel(s)
#editor.endUndoAction()

notepad.menuCommand(MENUCOMMAND.SEARCH_FINDNEXT)
