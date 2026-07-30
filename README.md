# Ansible Role: Dedcon

This role installs Dedcon server.

Supported distributions:

- Debian family:
  - Debian
  - Ubuntu

- RedHat family:
  - RHEL
  - CentOS
  - Rocky Linux
  - AlmaLinux


The role installs required 32-bit runtime libraries,
downloads Dedcon server archive and configures service user.

## Requirements

- x86_64 host with i686/i386 multilib support

## Docker

Dockerfile contains standalone Docker image build
for Dedcon server.
