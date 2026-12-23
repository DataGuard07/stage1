from tracker import add_expense

def test_new_category():
    expenses = {}
    add_expense(expenses, "food", 50)
    assert expenses == {"food": 50}

test_new_category()
print("All tests passed")