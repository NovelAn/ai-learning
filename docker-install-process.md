# Docker安装指南（2025年最新版）

## 🎯 系统要求

### macOS
- **系统版本**：macOS 12 Monterey 或更高版本
- **内存要求**：至少 8GB RAM
- **芯片支持**：Apple Silicon (M1/M2/M3) 和 Intel 芯片均支持

⚠️ **注意**：你的当前系统版本为 macOS 11，需要先升级系统才能安装Docker Desktop

### Linux（Ubuntu/Debian）
- 内核版本 3.10 或更高
- 64位操作系统
- 支持 x86_64、armhf、aarch64

### Windows
- Windows 10 64-bit: Pro、Enterprise 或 Education 版（Build 15063 或更高）
- Windows 11
- 支持 WSL2（推荐）

---

## 📱 macOS 详细安装步骤

### 第一步：升级系统（你必须完成）
```bash
# 检查当前系统版本
sw_vers -productVersion

# 升级步骤：
1. 打开 Apple 菜单 > 系统偏好设置 > 软件更新
2. 下载并安装最新的 macOS 更新
3. 升级到 macOS 12 Monterey 或更高版本
```

### 第二步：下载 Docker Desktop
1. 访问官网：https://www.docker.com/products/docker-desktop/
2. 点击 "Docker Desktop for Mac" 按钮
3. 选择对应芯片的版本：
   - **Apple Silicon (M1/M2)**：选择 "Mac with Apple芯片"
   - **Intel 芯片**：选择 "Mac with Intel芯片"

### 第三步：安装 Docker
```bash
# 1. 打开下载的 .dmg 文件
# 2. 拖动 Docker 图标到 Applications 文件夹
# 3. 从 Launchpad 或 Applications 启动 Docker Desktop
# 4. 接受许可协议

# 替换命令行安装方式（可选）
brew install --cask docker
```

### 第四步：验证安装
```bash
# 检查版本
docker --version

# 运行测试容器（首次运行会自动下载）
docker run hello-world

# 检查 Docker 状态
docker info
```

---

## 🐧 Linux 安装步骤

### Ubuntu/Debian 快速安装
```bash
# 1. 卸载旧版本（可选）
sudo apt-get remove docker docker-engine docker.io containerd runc

# 2. 设置仓库
sudo apt-get update
sudo apt-get install ca-certificates curl gnupg lsb-release

# 3. 添加 Docker 官方 GPG 密钥
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

# 4. 设置稳定版仓库
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# 5. 安装 Docker Engine
sudo apt-get update
sudo apt-get install docker-ce docker-ce-cli containerd.io docker-compose-plugin

# 6. 验证安装
sudo docker run hello-world

# 7. 添加用户到 docker 组（避免每次使用 sudo）
sudo usermod -aG docker $USER
newgrp docker
```

---

## 🪟 Windows 安装步骤

### 方式一：Docker Desktop（推荐）
1. 访问：https://www.docker.com/products/docker-desktop/
2. 下载 Windows 安装程序
3. 运行安装程序
4. 按照向导完成安装
5. 重启电脑（如果需要）

### 要求
- 启用 WSL2（Windows Subsystem for Linux 2）
- 启用虚拟化（在 BIOS 中设置）

---

## 🎯 数据分析专用配置

### 推荐的数据科学镜像
```bash
# Jupyter 数据科学全家桶（最常用的）
docker run -it --rm -p 8888:8888 jupyter/scipy-notebook

# 简化版 Python + pandas + matplotlib
docker run -it --rm python:3.9 bash
pip install pandas matplotlib seaborn
```

### 创建你的数据分析容器
```bash
# 1. 创建工作目录
mkdir ~/docker-data-analysis
cd ~/docker-data-analysis

# 2. 创建 Dockerfile
cat > Dockerfile << 'EOF'
FROM python:3.9-slim
RUN pip install pandas matplotlib seaborn jupyter
WORKDIR /workspace
CMD ["bash"]
EOF

# 3. 构建镜像
docker build -t data-analysis .

# 4. 运行容器（挂载当前目录）
docker run -it --rm -v $(pwd):/workspace data-analysis
```

---

## 🔧 常用 Docker 命令

```bash
# 查看 Docker 版本
docker --version

# 查看运行中的容器
docker ps

# 查看所有容器（包括停止的）
docker ps -a

# 查看镜像
docker images

# 删除镜像
docker rmi 镜像ID/名称

# 删除容器
docker rm 容器ID/名称

# 清理未使用的资源
docker system prune
```

---

## ⚠️ 常见问题

### 1. macOS 11 无法安装 Docker Desktop
**解决方案**：首先升级您的 macOS 到 12 或更高版本

### 2. 启动 Docker Desktop 失败
```bash
# 检查日志
Console.app > 崩溃报告

# 重置 Docker
rm -rf ~/Library/Containers/com.docker.docker
cd /Applications
open Docker.app
```

### 3. 权限问题
```bash
# 添加用户到 docker 组（Linux）
sudo usermod -aG docker $USER

# 重新登录或运行
newgrp docker
```

---

## 🎉 验证安装成功

运行以下命令，如果看到欢迎信息，说明安装成功：
```bash
docker run hello-world
```

首次运行时会自动下载测试镜像，看到 "Hello from Docker!" 就代表一切正常！

---

## 📋 下一步计划

1. ✅ 升级 macOS 到 12 或更高版本
2. ✅ 根据本指南安装 Docker Desktop
3. ✅ 运行 hello-world 验证安装
4. 🎯 学习容器化你的 salary_analysis.py 脚本

**完成后告诉我，我们继续学习如何容器化你的数据分析项目！** 🚀