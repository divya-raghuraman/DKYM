# capitalize_words utility

Small script to capitalize a list of words. Supports three modes: "capitalize" (default), "upper", and "title".

## Collaboration / Sharing

To collaborate with others, publish this folder to a remote Git hosting service (GitHub, GitLab, Bitbucket) and invite collaborators. A simple workflow:

- Initialize a local git repo and push to a remote:

```bash
# initialize a git repo and push to a new GitHub repo (replace URL)
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin <your-remote-repo-url>
git push -u origin main
```

- Create branches for features, open pull requests for review, and merge when ready. See `CONTRIBUTING.md` for more details.

If you'd like, I can also initialize the git repository here and make the initial commit for you (I won't be able to push to a remote without the repo URL and credentials).
Usage examples:

Run with command-line arguments:

    python3 capitalize_words.py hello world

Read newline-separated words from stdin:

    printf "hello\nWORLD\n" | python3 capitalize_words.py --stdin

JSON in/out via stdin (useful for scripting):

    echo '["hello","world"]' | python3 capitalize_words.py --stdin --json --mode upper

Run tests:

    python3 -m unittest test_capitalize_words.py
