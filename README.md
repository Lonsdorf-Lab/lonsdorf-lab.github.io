
  ![on-push](../../actions/workflows/on-push.yaml/badge.svg)
  ![on-pull-request](../../actions/workflows/on-pull-request.yaml/badge.svg)
  ![on-schedule](../../actions/workflows/on-schedule.yaml/badge.svg)

  # Website of Lonsdorf Lab

  Visit **[lonsdorf-lab.github.io](https://lonsdorf-lab.github.io)** 🚀

  _Built with [Lab Website Template](https://greene-lab.gitbook.io/lab-website-template-docs)_

  ## Project publications

  Add a `publications` list to the YAML front matter of a file in `_projects`.
  Enter bare DOIs as shown below.

  ```yaml
  publications:
    - "10.1016/j.brat.2026.105176"
  ```

  The citation workflow resolves the list before building the site. For a local
  build, run `python _cite/cite.py` from the repository root with the citation
  dependencies installed, then build with Jekyll. Unresolved DOIs are reported
  in the citation log. Projects without resolved publications omit the section.
