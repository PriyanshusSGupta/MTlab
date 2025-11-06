import pytest
from mt_tools.cli import main

def test_cli_main(capsys):
    # Call the main function of the CLI
    main()

    # Capture the output
    captured = capsys.readouterr()

    # Check if the output contains expected text
    assert "Usage" in captured.out  # Adjust this based on actual expected output
    assert "Options" in captured.out  # Adjust this based on actual expected output

def test_cli_invalid_command(capsys):
    # Simulate an invalid command
    with pytest.raises(SystemExit):
        main(["invalid_command"])

    # Capture the output
    captured = capsys.readouterr()

    # Check if the output contains error message
    assert "Error" in captured.out  # Adjust this based on actual expected output