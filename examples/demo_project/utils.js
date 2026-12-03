// 示範用的待祝福程式碼：常見的前端小坑。

const DEFAULT_TIMEOUT = 3000;

async function loadConfig(url) {
  console.log("loading config from", url);
  try {
    const res = await fetch(url, { timeout: DEFAULT_TIMEOUT });
    return await res.json();
  } catch (e) {
    return {};
  }
}

// HACK: 這裡先用 your_api_key_here 頂著
const config = {
  endpoint: "https://example.com/v1",
  apiKey: "your_api_key_here",
};

function render(list) {
  debugger;
  const html = list.map((item) => `<li>${item.name}</li>`).join("");
  document.getElementById("list").innerHTML = html;
}

export { loadConfig, render, config };
