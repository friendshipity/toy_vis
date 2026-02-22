# toy_vis

Y 染色体单倍群地区聚类可视化（3D 交互）。

## 本地运行

```bash
python serve.py
```

默认监听 `0.0.0.0:8000`，也支持通过环境变量覆盖：

```bash
PORT=3000 python serve.py
```

打开浏览器访问：

- `http://127.0.0.1:8000/`

> 说明：服务端做了路由回退（fallback），即使预览环境请求了非根路径，也会回退到 `index.html`，避免 `Not Found`。
