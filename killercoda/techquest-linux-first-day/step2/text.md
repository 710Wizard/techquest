# Ticket 2: a shared folder for the team

The support team needs **/srv/support**:

- owned by user **root** and group **support**
- members of support can read and write; nobody else can see inside
- new files should automatically belong to the support group (the **setgid** bit)

```
mkdir -p /srv/support
chown root:support /srv/support
chmod 2770 /srv/support
ls -ld /srv/support
```{{exec}}

`2770` = setgid (2) + owner rwx (7) + group rwx (7) + others nothing (0). The listing should start with `drwxrws---`.
