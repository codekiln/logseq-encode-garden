logseq-entity:: [[Logseq/Entity/Software/Project]]

- # [Ansible](https://docs.ansible.com/)
	- Red Hat's configuration management tool: playbooks of YAML tasks, each a call to a module, run over SSH or on the local machine. Written in [[Python]]; `ansible-core` is the engine and collections such as `community.general` add modules.
	- **Package names** — `ansible.builtin.package` hands the name to whichever package manager it finds and "will not 'translate' them per distribution"; a playbook keeps per-OS names in variables itself ([package module](https://docs.ansible.com/ansible/latest/collections/ansible/builtin/package_module.html)).
	- **Dry run** — `--check` asks each module to report what it would change, and `--diff` prints before and after; support varies by module ([check mode](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_checkmode.html)).
	- **Layered variables** — group_vars/all, then a group, then host_vars, then extra vars, which "always win precedence" ([variable precedence](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_variables.html)).
