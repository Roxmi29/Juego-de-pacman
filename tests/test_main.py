from demo_proyecto import main

def test_main_output(capsys):
    main.main()
    captured = capsys.readouterr()
    assert "Hola Miguel" in captured.out