#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
def main_fnc():
  ctl = 'git remote -v'
  p = os.popen (ctl);
  r = p.readlines();
  p.close();
  s = ''
  for line in r:
    pos = line.find ('(push)')
    if pos > 0:
      s = line [:pos-1]
  if (len(s) == 0):      return
  v = s.split ('\t')
  v = v[1].split ('/')
  if (len(v) != 5):      return
  if (v[0] != 'https:'): return
  c = v[4].find ('.git')
  if c > 0: v[4] = v[4][:c]
  print (v);
  cmd = 'git remote set-url origin ' + 'git@' + v[2] + ':' + v[3] + '/' + v[4]
  print (cmd)
  os.system (cmd)
  os.system (ctl)

if __name__ == "__main__":
  main_fnc()
  
