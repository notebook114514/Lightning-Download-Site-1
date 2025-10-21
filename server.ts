import express from 'express'; // 默认导入整个express模块
const { Request, Response } = express; // 从默认导入中解构Request和Response类型
import { exec } from 'child_process';
import cors from 'cors';

const app = express();
app.use(express.json());
app.use(cors());

app.post('/api/x1', (req: Request, res: Response) => {
  const { messages } = req.body;
  const messagesStr = JSON.stringify(messages).replace(/'/g, "\\'");
  exec(`python spark_x1_api.py --messages '${messagesStr}'`, (error, stdout, stderr) => {
    if (error) {
      console.error(`Python执行错误: ${error.message}`);
      return res.status(500).json({ error: "Python脚本执行失败", detail: stderr });
    }
    try {
      const result = JSON.parse(stdout);
      res.json(result);
    } catch (parseError) {
      console.error(`解析Python输出失败: ${parseError.message}`);
      res.status(500).json({ error: "解析Python输出失败", detail: stdout });
    }
  });
});

const PORT = 3000;
app.listen(PORT, () => {
  console.log(`TS后端服务运行在 http://localhost:${PORT}`);
});
