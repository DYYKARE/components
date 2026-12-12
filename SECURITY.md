# Security

## Reporting a problem

Please don't report a security problem in a public issue. Report it privately instead:

- on GitHub, through **[Report a vulnerability](https://github.com/spidder-dev/components/security/advisories/new)** (the Security tab of this repository), or
- by email to **thecodeheist01@gmail.com**.

Say which component is affected, which version (`spidder --version` names it), and how to reproduce the problem. We'll reply as soon as we can, keep you updated until it's fixed, and credit you in the release notes unless you'd rather not be named.

## What counts

Components run in the browsers of everyone who uses an app built with them. Examples of problems worth a private report:

- a component that puts text it is given into the page as HTML, so that a user's input could run a script;
- a component that sends data somewhere it shouldn't;
- anything in this repository's release process that could let someone publish a package that isn't ours.

Problems in the spidder compiler can be reported the same way. We'll pass them on.

## Supported versions

Fixes go into the newest release of [spidder-ui](https://pypi.org/project/spidder-ui/). `pip install -U spidder-ui` gets it.
