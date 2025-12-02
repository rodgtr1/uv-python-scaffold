![uvmk-uv-python-scaffolding-thumb](https://github.com/user-attachments/assets/71c29aa5-7348-425d-ba7b-7947e626b542)

# uvmk (uv make-python scaffold)

`uvmk` is a tiny global CLI that scaffolds a new Python project using `uv`:

- `uv init <name>`
- `uv venv`
- creates `main.py`

It pairs nicely with a shell helper (`mkpy`) that:
- runs `uvmk`
- `cd`s into the new project
- activates the venv
- prints a clean “ready” message

> Why the helper? A CLI program can’t change your current shell’s directory or environment variables. The shell function runs **in your current shell**, so `cd` and `source` stick.

---

## Prerequisites

- `uv` installed and available on your PATH
- macOS with `zsh` (other shells are similar)
- see further down for Windows

---

## Install `uvmk` as a global command

From the root of this repo:

```sh
uv tool install .
```

If uv warns that the tool bin directory isn’t on your PATH, run:

```sh
uv tool update-shell
```

Then restart your terminal.

Verify:

```sh
which uvmk
uvmk --help
```

## Add the mkpy helper (recommended)

Add this function to your`~/.zshrc`:

```sh
mkpy() {
  local name="$1"
  [[ -z "$name" ]] && { echo "Usage: mkpy <projectname>"; return 2; }

  # Capture ALL output; only print it if uvmk fails.
  local out
  out="$(uvmk "$name" 2>&1)" || { echo "$out"; return 1; }

  cd "$name" || return $?
  source ".venv/bin/activate" || return $?

  echo "✅ $name activated and ready"
}
```

Reload your shell:

```sh
source ~/.zshrc
```

## Usage

Create + enter + activate:

```sh
mkpy myproject
```

You should end up inside myproject/ with the venv activated.

## Updating after changes

If you pull updates to this repo and want to reinstall the CLI:

```sh
uv tool uninstall uvmk
uv tool install .
rehash
```

## Windows (PowerShell) helper

You can get the same “create + cd + activate + ready message” flow in PowerShell by adding a function to your PowerShell profile.

### 1) Open your PowerShell profile

In PowerShell, run:

```powershell
notepad $PROFILE
```

If it says the file doesn’t exist, create it:

```powershell
New-Item -ItemType File -Path $PROFILE -Force
notepad $PROFILE
```

### 2) Add the `mkpy` function

Paste this into your profile:

```powershell
function mkpy {
  param(
    [Parameter(Mandatory = $true)]
    [string]$Name
  )

  # Capture ALL output; only print it if uvmk fails.
  $out = & uvmk $Name 2>&1
  if ($LASTEXITCODE -ne 0) {
    $out | Write-Host
    return
  }

  Set-Location $Name
  .\.venv\Scripts\Activate.ps1

  Write-Host "✅ $Name activated and ready"
}
```

### 3) Reload your profile

Either restart PowerShell, or run:

```powershell
. $PROFILE
```

### 4) Use it

```powershell
mkpy myproject
```

### If script activation is blocked

If you see an execution policy error when activating, run this once:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

(Or for just the current session:)

```powershell
Set-ExecutionPolicy -Scope Process Bypass
```

