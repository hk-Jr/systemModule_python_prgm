import sys
if len(sys.argv) !=3:
  print("usage: python std.py <name> <roll>")
  sys.exit(1)

#sys.argv[0] is always the program name
script_name=sys.argv[0]
name=sys.argv[1]
rollNo=sys.argv[2]

print(f"script name:{script_name}\nName:{name}\nRoll No:{rollNo}")
