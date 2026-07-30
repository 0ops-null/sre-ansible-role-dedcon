import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ["MOLECULE_INVENTORY_FILE"]
).get_hosts("all")


def test_dedcon_user_exists(host):
    user = host.user("dedcon")

    assert user.exists
    assert user.home == "/srv/dedcon"


def test_dedcon_symlink_exists(host):
    f = host.file("/srv/dedcon")

    assert f.exists
    assert f.is_symlink


def test_dedcon_directory_exists(host):
    f = host.file("/srv/dedcon/dir")

    assert f.exists
    assert f.is_directory


def test_dedcon_binary_exists(host):
    f = host.file("/srv/dedcon/dedcon")

    assert f.exists
    assert f.mode & 0o111

