from student_marks import calculate

def test_eligible():
    assert calculate([80, 70, 60, 90, 50]) == (350, 70.0, "Pass", "Eligible")

def test_ineligible():
    assert calculate([50, 50, 50, 50, 50]) == (250, 50.0, "Pass", "Ineligible")

def test_fail():
    assert calculate([80, 70, 30, 90, 50]) == (320, 64.0, "Fail", "Eligible")
