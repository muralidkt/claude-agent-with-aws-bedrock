# Claude Agent with AWS Bedrock (EU Region)

A Python CLI chat interface for Claude Agent SDK using AWS Bedrock, configured for EU region (`eu-central-1`) to ensure GDPR compliance. All environment variables are pre-configured in `pyproject.toml` for easy setup with Hatch.

## Prerequisites

- Node.js and npm
- Python 3.10+
- AWS account with Bedrock access
- Access to Claude Sonnet 4.5 model in Bedrock
- IAM permissions for Bedrock (see [IAM configuration docs](https://code.claude.com/docs/en/amazon-bedrock#iam-configuration))

## Quick Start with Hatch (Recommended)

### 1. Install Dependencies

```bash
# Install Claude Code CLI
npm install -g @anthropic-ai/claude-code

# Install Hatch
pip install hatch
```

### 2. Configure AWS Credentials

Choose one method:

**Option A: AWS CLI (Simplest)**
```bash
aws configure
# Enter your AWS credentials and set region to eu-central-1
```

**Option B: AWS SSO**
```bash
aws sso login --profile=your-profile-name
```

Then edit `pyproject.toml` line 65 to uncomment and set your profile:
```toml
AWS_PROFILE = "your-profile-name"
```

**Option C: Direct Credentials in pyproject.toml**

Edit lines 67-68 in `pyproject.toml`:
```toml
AWS_ACCESS_KEY_ID = "your-key-id"
AWS_SECRET_ACCESS_KEY = "your-secret-key"
```

### 3. Run

```bash
# Enter Hatch environment (environment variables auto-loaded from pyproject.toml)
hatch shell

# Run the chat
hatch run chat
```

That's it! All Claude/Bedrock environment variables are pre-configured in `pyproject.toml`.

## Alternative: Setup with pip

If you prefer not to use Hatch:

### 1. Install Dependencies

```bash
npm install -g @anthropic-ai/claude-code
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
# Configure AWS credentials
aws configure

# Copy and edit environment variables
cp env.example .env
# Edit .env to set your AWS credentials
source .env
```

### 3. Run

```bash
python -m claude_agent_bedrock
```

## Usage

Once running, you can:
- Chat with Claude by typing your message and pressing Enter
- Type `exit` or `quit` to end the session
- Type `clear` to clear the screen
- Press `Ctrl+C` to interrupt

Claude can use tools like Read, Write, Bash, Edit, Grep, Glob, and TodoWrite to help you with coding tasks.

### Alternative Ways to Run

After installing with pip, you can also run using:

```bash
# Install in development mode (makes the claude-chat command available)
pip install -e .

# Then run the command
claude-chat
```

Or run directly as a module without installation:
```bash
python -m claude_agent_bedrock
```

## Configuration

### Pre-configured Environment Variables

The following environment variables are already set in `pyproject.toml`:

```toml
CLAUDE_CODE_USE_BEDROCK = "1"
AWS_REGION = "eu-central-1"
ANTHROPIC_MODEL = "eu.anthropic.claude-sonnet-4-5-20250929-v1:0"
ANTHROPIC_SMALL_FAST_MODEL = "eu.anthropic.claude-sonnet-4-5-20250929-v1:0"
ANTHROPIC_SMALL_FAST_MODEL_AWS_REGION = "eu-central-1"
CLAUDE_CODE_MAX_OUTPUT_TOKENS = "4096"
MAX_THINKING_TOKENS = "1024"
```

### Why EU Region?

This setup uses EU-specific models in `eu-central-1` to ensure:
- **Data Residency**: All data processing happens within the EU
- **GDPR Compliance**: Meets data protection requirements
- **No Data Transfers**: Data never leaves the EU region

### Customization

To use a different region or model:

1. Edit `pyproject.toml` in the `[tool.hatch.envs.default.env-vars]` section
2. Change `AWS_REGION` to your preferred region (e.g., `us-east-1`)
3. Update `ANTHROPIC_MODEL` to match your region:
   - US models: `us.anthropic.claude-sonnet-4-5-20250929-v1:0`
   - Global inference profiles: `global.anthropic.claude-sonnet-4-5-20250929-v1:0`
   - See [available models](https://docs.aws.amazon.com/bedrock/latest/userguide/models-supported.html)

You can also customize the allowed tools in `src/claude_agent_bedrock/cli.py`:
```python
allowed_tools=["Read", "Write", "Bash", "Edit", "Grep", "Glob", "TodoWrite"]
```

## Troubleshooting

### "Claude Code CLI not found"
```bash
npm install -g @anthropic-ai/claude-code
# Verify installation
claude-code --version
```

### "Model not available in region"
Check available models in your region:
```bash
aws bedrock list-inference-profiles --region eu-central-1
```

If the model isn't available, you may need to:
1. Request model access in the AWS Bedrock console
2. Submit use case details (required for first-time users)
3. Wait for approval (usually instant for standard models)

### AWS Credential Errors
```bash
# Verify your credentials are working
aws sts get-caller-identity

# Check if you have the right region configured
aws configure get region
```

Common issues:
- Make sure you have IAM permissions for Bedrock (see [IAM docs](https://code.claude.com/docs/en/amazon-bedrock#iam-configuration))
- If using SSO, ensure you've run `aws sso login`
- Check that your credentials haven't expired

### Environment Variables Not Loading (Hatch)
```bash
# Exit and re-enter the Hatch shell
exit
hatch shell

# Or rebuild the environment
hatch env prune
hatch shell
```


**Note**: Uses the standard `src/` layout for Python packages, following modern packaging best practices.

## Security Notes

⚠️ **Important**: Never commit AWS credentials to version control

- The `.gitignore` is configured to exclude sensitive files (`.env`, `.aws/`, etc.)
- If using Option C (credentials in `pyproject.toml`), make sure to:
  - Never commit these changes: `git update-index --assume-unchanged pyproject.toml`
  - Or better: use AWS CLI or SSO instead

## Resources

- [Claude Code on AWS Bedrock](https://code.claude.com/docs/en/amazon-bedrock) - Official setup guide
- [Claude Agent SDK Documentation](https://docs.claude.com/de/docs/agent-sdk/python) - SDK reference
- [AWS Bedrock Documentation](https://docs.aws.amazon.com/bedrock/) - AWS Bedrock docs
- [Hatch Documentation](https://hatch.pypa.io/) - Learn more about Hatch

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests


