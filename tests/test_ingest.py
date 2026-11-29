from reposage.ingest import iter_files


def test_repository_walk_excludes_secrets_and_caches(tmp_path):
    (tmp_path / "app.py").write_text("print('ok')")
    (tmp_path / ".env").write_text("TOKEN=private")
    (tmp_path / "private.pem").write_text("key")
    cache = tmp_path / ".cache"
    cache.mkdir()
    (cache / "model.txt").write_text("model")

    assert list(iter_files(str(tmp_path))) == [str(tmp_path / "app.py")]
