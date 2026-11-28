from prc.command import normalize_command, Command, cmd
from prc import FullUser, IdUser

def test_normalize_command():
    assert normalize_command("h") == ":h"
    assert normalize_command(":h") == ":h"
    
def test_command_payload_and_dangerous():
    c = Command(text="kick all")
    assert c.text == ":kick all"
    assert c.payload == {"command": ":kick all"}
    assert c.dangerous is True
    
def test_cmd_factory():
    # recognized command
    c = cmd.pm(FullUser("Alice", 123), "Hello")
    assert isinstance(c, Command)
    assert c.text == ":pm Alice Hello"
    assert c.dangerous is False
    
    # unrecognized command
    c = cmd.something("Hello", IdUser(456))
    assert isinstance(c, Command)
    assert c.text == ":something Hello 456"

def test_cmd_factory_with_multiple_users():
    users = [
        FullUser("Alice", 123),
        FullUser("Bob", 456),
        FullUser("Charlie", 789)
    ]
    
    c = cmd.pm(users, "Hello")
    assert isinstance(c, Command)
    assert c.text == ":pm Alice,Bob,Charlie Hello"

def test_cmd_factory_with_location():
    x, y, z = 100, 200, 300
    c = cmd.tpc("Bob", (x, y, z))
    
    assert isinstance(c, Command)
    assert c.dangerous is False
    assert c.text == ":tpc Bob 100,200,300"
