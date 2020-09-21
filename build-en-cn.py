#!/usr/bin/env python
# coding: utf-8

import re
import sys

def build(fn, cnfn, enfn):
    with open(fn, 'r') as f:
        lines = f.readlines()

    cnlines = []
    enlines = []
    for l in lines:
        cn = re.match(r'^([0-9-.# ∴∵>]*)cn: (.*)', l)
        en = re.match(r'^([0-9-.# ∴∵>]*)en: (.*)', l)
        if cn is None:
            if en is None:
                enlines.append(l)
                cnlines.append(l)
            else:
                enlines.append(en.groups()[0] + en.groups()[1] + '\n')
        else:
            cnlines.append(cn.groups()[0] + cn.groups()[1] + '\n')

    with open(cnfn, 'w') as f:
        f.write('<!-- built with "make i18n", do not edit-->\n')
        f.write(''.join(cnlines))

    with open(enfn, 'w') as f:
        f.write('<!-- built with "make i18n", do not edit-->\n')
        f.write(''.join(enlines))

if __name__ == "__main__":
    fn = sys.argv[1]
    cnfn = fn + '-cn.md'
    enfn = fn + '.md'
    tmpl_fn = fn + '.tmpl'
    build(tmpl_fn, cnfn, enfn)



