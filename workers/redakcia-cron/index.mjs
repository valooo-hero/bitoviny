export default {
  async scheduled(_controller, env) {
    if (!env.GITHUB_DISPATCH_TOKEN) {
      throw new Error('Chýba tajomstvo GITHUB_DISPATCH_TOKEN.');
    }

    const response = await fetch(
      'https://api.github.com/repos/valooo-hero/bitoviny/actions/workflows/redakcia.yml/dispatches',
      {
        method: 'POST',
        headers: {
          Accept: 'application/vnd.github+json',
          Authorization: `Bearer ${env.GITHUB_DISPATCH_TOKEN}`,
          'Content-Type': 'application/json',
          'User-Agent': 'bitoviny-redakcia-cron',
          'X-GitHub-Api-Version': '2026-03-10',
        },
        body: JSON.stringify({ ref: 'main', inputs: { pocet: '8' } }),
      },
    );

    if (!response.ok) {
      throw new Error(`GitHub nespustil Redakciu (HTTP ${response.status}).`);
    }
  },
};
