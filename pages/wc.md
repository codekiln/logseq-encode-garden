logseq-entity:: [[Logseq/Entity/Software/Project]]

- # [wc](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/wc.html)
	- The Unix utility that counts the lines, words and characters in its input. The POSIX standard defines it, and each system ships its own copy.
	- On [[Omarchy]] and other Linux systems it comes from [GNU coreutils](https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html); on [[MacOS]] it comes from [FreeBSD](https://man.freebsd.org/cgi/man.cgi?query=wc).
	- The two print a count differently. `wc -l <file` prints `1` on Linux and `       1` on macOS, with leading spaces. A script that compares the output as text, such as `[ "$(wc -l <file)" = 1 ]`, passes on Linux and fails on macOS. Comparing it as a number, with `-eq`, works on both.
