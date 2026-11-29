'use strict';
const element = id => document.getElementById(id);
let busy = false;
async function api(path, options) {
    const response = await fetch(path, Object.assign({credentials: 'same-origin'}, options));
    const body = await response.json();
    if (!response.ok) {
        if (response.status === 401) element('login').hidden = false;
        throw new Error(body.error || '请求失败');
    }
    return body;
}
async function refresh() {
    const state = await api('admin/state');
    element('publish').hidden = false;
    element('login').hidden = true;
    element('releases').replaceChildren();
    element('build').value = state.releases.length ? Math.max(...state.releases.map(x => x.build)) + 1 : 2026112902;
    for (const release of state.releases) {
        const article = document.createElement('article');
        const title = document.createElement('h3');
        title.textContent = release.version + ' · ' + release.build;
        const notes = document.createElement('p');
        notes.textContent = release.notes;
        const stamp = document.createElement('small');
        stamp.textContent = new Date(release.publishedAt * 1000).toLocaleString('zh-CN');
        article.append(title, notes, stamp);
        element('releases').append(article);
    }
    element('status').textContent = state.releases.length ? '客户端启动后会检查最新版本。' : '尚未发布更新。客户端检查时会静默跳过。';
}
element('publish').addEventListener('submit', async event => {
    event.preventDefault();
    if (busy) return;
    const file = element('package').files[0];
    if (!file || file.size > 512 * 1024 * 1024 || !file.name.endsWith('.asar')) {
        element('status').textContent = '请选择不超过 512 MiB 的 app.asar 文件。';
        return;
    }
    busy = true;
    element('submit').disabled = true;
    element('progress').hidden = false;
    element('progress').value = 0;
    try {
        const upload = await api('admin/uploads', {method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({version: element('version').value, build: Number(element('build').value), notes: element('notes').value, size: file.size})});
        for (let offset = 0; offset < file.size;) {
            const chunk = file.slice(offset, offset + upload.chunkSize);
            let result;
            for (let attempt = 0; attempt < 3; attempt++) {
                try {
                    result = await api('admin/uploads/' + upload.id + '/chunk?offset=' + offset,
                        {method: 'POST', headers: {'Content-Type': 'application/octet-stream'}, body: chunk});
                    break;
                } catch (error) {
                    if (attempt === 2) throw error;
                    await new Promise(resolve => setTimeout(resolve, 1000));
                }
            }
            offset = result.offset;
            element('progress').value = Math.round(offset * 100 / file.size);
            element('status').textContent = '正在上传 ' + element('progress').value + '%';
        }
        element('status').textContent = '上传完成，正在校验并签名…';
        await api('admin/uploads/' + upload.id + '/publish', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: '{}'});
        await refresh();
        element('status').textContent = '更新已发布。客户端在下次启动时显示版本号和更新日志。';
    } catch (error) {
        element('status').textContent = error.message;
    } finally {
        busy = false;
        element('submit').disabled = false;
    }
});
window.addEventListener('beforeunload', event => { if (busy) { event.preventDefault(); event.returnValue = ''; } });
refresh().catch(error => { element('status').textContent = error.message; });
