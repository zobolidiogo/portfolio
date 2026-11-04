import asyncio
import os
import sys
import httpx
from playwright.async_api import async_playwright
from urllib.parse import urlparse

async def fetch_resource(client: httpx.AsyncClient, url: str) -> str:
    """Busca o conteúdo de um arquivo CSS ou JS externo."""
    try:
        response = await client.get(url, timeout=10.0, follow_redirects=True)
        if response.status_code == 200:
            return response.text
        else:
            return f"/* Erro ao carregar {url}: Status {response.status_code} */"
    except Exception as e:
        return f"/* Erro ao carregar {url}: {str(e)} */"

async def inline_full_html(url: str, output_file: str = "pagina_completa.html"):
    async with async_playwright() as p:
        # Inicia o navegador
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = await context.new_page()

        print(f"Navegando até: {url}...")
        # 'networkidle' espera até que não haja requisições ativas por pelo menos 500ms
        await page.goto(url, wait_until="networkidle")

        print("Página carregada. Mapeando scripts e estilos na ordem do DOM...")

        # Coleta todas as tags <link rel="stylesheet"> e <script src="..."> na ordem exata do DOM
        resources = await page.evaluate("""() => {
            const list = [];
            const elements = document.querySelectorAll('link[rel="stylesheet"], script');
            
            elements.forEach((el, index) => {
                if (el.tagName.toLowerCase() === 'link' && el.href) {
                    list.push({
                        type: 'css',
                        url: el.href,
                        index: index
                    });
                } else if (el.tagName.toLowerCase() === 'script') {
                    if (el.src) {
                        list.push({
                            type: 'js_external',
                            url: el.src,
                            index: index
                        });
                    }
                }
            });
            return list;
        }""")

        print(f"Encontrados {len(resources)} recursos externos. Baixando arquivos...")

        # Baixa os arquivos CSS/JS em paralelo
        async with httpx.AsyncClient(headers={"User-Agent": "Mozilla/5.0"}, verify=False) as client:
            download_tasks = [fetch_resource(client, item['url']) for item in resources]
            contents = await asyncio.gather(*download_tasks)

            for item, content in zip(resources, contents):
                item['content'] = content

        print("Injetando código direto nas tags HTML...")

        # Reemplaça as tags externas por inline na ordem original
        await page.evaluate("""(resources) => {
            const elements = document.querySelectorAll('link[rel="stylesheet"], script');
            
            resources.forEach(res => {
                const el = elements[res.index];
                if (!el) return;

                if (res.type === 'css') {
                    // Substitui <link> por <style>
                    const styleEl = document.createElement('style');
                    styleEl.textContent = `\n/* Inline CSS de ${res.url} */\n` + res.content;
                    if (el.media) styleEl.media = el.media;
                    el.parentNode.replaceChild(styleEl, el);

                } else if (res.type === 'js_external') {
                    // Remove atributo src e coloca o código no corpo da tag <script>
                    el.removeAttribute('src');
                    el.textContent = `\n/* Inline JS de ${res.url} */\n` + res.content;
                }
            });
        }""", resources)

        # Captura o HTML completo e atualizado
        final_html = await page.content()

        await browser.close()

        # Salva o resultado no arquivo final
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(final_html)

        print(f" Sucesso! Arquivo HTML gerado com sucesso em: {os.path.abspath(output_file)}")

if __name__ == "__main__":
    url_alvo = sys.argv[1] if len(sys.argv) > 1 else "https://vanillacream.com.br/pagina/vip-black-november"
    domain = urlparse(url_alvo).netloc or url_alvo
    if domain.startswith("www."):
        domain = domain[4:]
    nome_limpo = domain.split('.')[0]
    nome_arquivo = f"pagina_completa_{nome_limpo}.html"
    
    asyncio.run(inline_full_html(url_alvo, nome_arquivo))