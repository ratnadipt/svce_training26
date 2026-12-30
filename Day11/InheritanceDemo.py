class Tester:
  def __init__(self, tester_id, tester_name):
    self.tester_id = tester_id
    self.tester_name = tester_name
  def login(self):
    print("Tester logged in!")

  def run(self):
    print("Testers are execution test cases!")

class ManualTester(Tester):
  def execute_manual_test(self):
    print("Manual tester is working!")

  def run(self):
    print("Manual tester is testing some cases.")

class AutomationTester(Tester):
  def execute_automation_tester(self):
    print("Automation tester is working!")


manual = ManualTester(11100, "Ratnadip")
manual.login()
manual.run()
manual.execute_manual_test()