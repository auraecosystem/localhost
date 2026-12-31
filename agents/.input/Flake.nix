{
  inputs = {
    lmlm-agents.url = "github:auraecosystem/lmlm-agents.nix";
  };

  # In your system packages:
  environment.systemPackages = with inputs.lmlm-agents.packages.${pkgs.stdenv.hostPlatform.system}; [
    claude-code
    opencode
    gemini-cli
    codex
    qwen3
    aspx
    qwenlm
    nexus
    codexlmlm
    qwen-code
    qwen-coder-next
    fasodel
    qwen-coder
    # ... other tools
  ];
}
