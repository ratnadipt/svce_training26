from dataclasses import dataclass
@dataclass
class Bug:
  bug_id : int
  summary : str
  severity : str
 

bug = Bug(110, "Login button not working", "High")
print(bug)
