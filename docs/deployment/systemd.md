# systemd Service (Linux)

AIZEN includes a systemd unit file for running the API server as a managed background service on Linux. This provides automatic startup on boot, crash recovery, and integration with standard Linux service management tools.

## Prerequisites

Before installing the service, ensure that:

1. AIZEN is installed in a virtual environment at `/opt/aizen/.venv` (or adjust paths accordingly).
2. A dedicated `aizen` system user exists (recommended for security).
3. An inference engine (such as Ollama) is running and accessible.

Create the user and installation directory:

```bash
sudo useradd --system --create-home --home-dir /opt/aizen aizen
sudo -u aizen python3 -m venv /opt/aizen/.venv
sudo -u aizen git clone https://github.com/a-i-z-e-n/AIZEN.git /opt/aizen/AIZEN
cd /opt/aizen/AIZEN && sudo -u aizen uv sync --extra server
```

## Installing the Service

Copy the unit file to the systemd directory, reload the daemon, and enable the service:

```bash
sudo cp deploy/systemd/aizen.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable aizen
sudo systemctl start aizen
```

Verify it is running:

```bash
sudo systemctl status aizen
```

## Service File Reference

The provided unit file at `deploy/systemd/aizen.service`:

```ini
[Unit]
Description=AIZEN API Server
After=network.target

[Service]
Type=simple
User=aizen
WorkingDirectory=/opt/aizen
ExecStart=/opt/aizen/.venv/bin/aizen serve --host 0.0.0.0 --port 8000
Restart=on-failure
RestartSec=5
Environment=HOME=/opt/aizen

[Install]
WantedBy=multi-user.target
```

### `[Unit]` Section

| Directive     | Value              | Description                                                                 |
|---------------|--------------------|-----------------------------------------------------------------------------|
| `Description` | `AIZEN API Server` | Human-readable name shown in `systemctl status` and logs.              |
| `After`       | `network.target`   | Delays startup until the network stack is available, since the server binds to a network socket and may need to reach a remote engine. |

### `[Service]` Section

| Directive          | Value                                                              | Description                                                                                     |
|--------------------|--------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| `Type`             | `simple`                                                           | The process started by `ExecStart` is the main service process. systemd considers the service started immediately. |
| `User`             | `aizen`                                                       | Runs the server as the `aizen` user rather than root, limiting the blast radius of any security issue. |
| `WorkingDirectory` | `/opt/aizen`                                                  | Sets the working directory for the process. This is where AIZEN looks for local files and writes data. |
| `ExecStart`        | `/opt/aizen/.venv/bin/aizen serve --host 0.0.0.0 --port 8000` | The command to start the server. Uses the full path to the `aizen` binary inside the virtual environment. |
| `Restart`          | `on-failure`                                                       | Automatically restarts the service if it exits with a non-zero exit code. Does not restart on clean shutdown (`systemctl stop`). |
| `RestartSec`       | `5`                                                                | Waits 5 seconds before attempting a restart, preventing rapid restart loops if the service crashes immediately on startup. |
| `Environment`      | `HOME=/opt/aizen`                                             | Sets the `HOME` environment variable so AIZEN finds its configuration at `~/.aizen/config.toml` (resolving to `/opt/aizen/.aizen/config.toml`). |

### `[Install]` Section

| Directive    | Value               | Description                                                                                 |
|--------------|---------------------|---------------------------------------------------------------------------------------------|
| `WantedBy`   | `multi-user.target` | The service starts when the system reaches multi-user mode (standard boot target for servers). `systemctl enable` creates a symlink under this target. |

## Configuration Options

### Changing the Bind Address and Port

Edit the `ExecStart` line to change the host or port:

```ini
ExecStart=/opt/aizen/.venv/bin/aizen serve --host 127.0.0.1 --port 9000
```

!!! tip
    Binding to `127.0.0.1` restricts access to localhost only. Use this when running behind a reverse proxy like Nginx or Caddy.

### Setting the Engine and Model

Pass additional flags to `aizen serve`:

```ini
ExecStart=/opt/aizen/.venv/bin/aizen serve --host 0.0.0.0 --port 8000 --engine ollama --model qwen3:8b
```

### Adding Environment Variables

Add multiple `Environment` directives or use `EnvironmentFile` for complex configurations:

```ini
[Service]
Environment=HOME=/opt/aizen
Environment=OPENJARVIS_ENGINE_DEFAULT=vllm
Environment=OPENJARVIS_OLLAMA_HOST=http://localhost:11434
```

Or load from a file:

```ini
[Service]
EnvironmentFile=/opt/aizen/.env
```

### Changing the User

If you prefer a different service user, update both the `User` directive and the paths:

```ini
[Service]
User=myuser
WorkingDirectory=/home/myuser/aizen
ExecStart=/home/myuser/aizen/.venv/bin/aizen serve --host 0.0.0.0 --port 8000
Environment=HOME=/home/myuser/aizen
```

### Using a Configuration File

Ensure the configuration file exists at the path where `HOME` points:

```bash
sudo -u aizen mkdir -p /opt/aizen/.aizen
sudo -u aizen cp config.toml /opt/aizen/.aizen/config.toml
```

The server reads `~/.aizen/config.toml` on startup, where `~` resolves from the `HOME` environment variable.

## Viewing Logs

AIZEN logs are captured by journald. View them with `journalctl`:

```bash
# View all logs for the service
sudo journalctl -u aizen

# Follow logs in real time
sudo journalctl -u aizen -f

# View logs since the last boot
sudo journalctl -u aizen -b

# View logs from the last hour
sudo journalctl -u aizen --since "1 hour ago"

# View only error-level messages
sudo journalctl -u aizen -p err
```

## Managing the Service

### Start, Stop, and Restart

```bash
# Start the service
sudo systemctl start aizen

# Stop the service
sudo systemctl stop aizen

# Restart the service (stop + start)
sudo systemctl restart aizen

# Reload configuration without full restart (sends SIGHUP)
sudo systemctl reload-or-restart aizen
```

### Check Status

```bash
sudo systemctl status aizen
```

Example output:

```
● aizen.service - AIZEN API Server
     Loaded: loaded (/etc/systemd/system/aizen.service; enabled; preset: enabled)
     Active: active (running) since Fri 2026-02-21 10:00:00 UTC; 2h ago
   Main PID: 12345 (aizen)
      Tasks: 4 (limit: 4915)
     Memory: 256.0M
        CPU: 1min 23s
     CGroup: /system.slice/aizen.service
             └─12345 /opt/aizen/.venv/bin/python /opt/aizen/.venv/bin/aizen serve --host 0.0.0.0 --port 8000
```

### Enable and Disable on Boot

```bash
# Enable automatic start on boot
sudo systemctl enable aizen

# Disable automatic start on boot
sudo systemctl disable aizen
```

### Apply Changes After Editing the Unit File

After modifying `/etc/systemd/system/aizen.service`, reload the systemd daemon and restart the service:

```bash
sudo systemctl daemon-reload
sudo systemctl restart aizen
```

## Running Alongside Ollama

If Ollama is also managed via systemd, you can add an ordering dependency so the AIZEN service waits for Ollama to start:

```ini
[Unit]
Description=AIZEN API Server
After=network.target ollama.service
Requires=ollama.service
```

| Directive  | Description                                                              |
|------------|--------------------------------------------------------------------------|
| `After`    | Ensures AIZEN starts after Ollama.                                  |
| `Requires` | If Ollama fails to start, AIZEN will not start either.              |

!!! note
    Use `Wants` instead of `Requires` if you want AIZEN to start even when Ollama is unavailable (for example, if you plan to start Ollama manually later).
