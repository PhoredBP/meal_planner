from src.access_securite import authentifier


def _comptes(tmp_path):
    chemin = tmp_path / "comptes.csv"
    chemin.write_text("nom,mot_de_passe\nadmin,secret\n", encoding="utf-8")
    return chemin


def test_identifiants_exacts(tmp_path):
    assert authentifier("admin", "secret", _comptes(tmp_path)) == "admin"


def test_espaces_dans_le_nom_refuses(tmp_path):
    chemin = _comptes(tmp_path)
    assert authentifier("admin ", "secret", chemin) is None
    assert authentifier(" admin", "secret", chemin) is None


def test_majuscules_refusees(tmp_path):
    assert authentifier("Admin", "secret", _comptes(tmp_path)) is None


def test_mauvais_mot_de_passe(tmp_path):
    chemin = _comptes(tmp_path)
    assert authentifier("admin", "autre", chemin) is None
    assert authentifier("admin", "secret ", chemin) is None