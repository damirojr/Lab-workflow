# SRE Lab - Kubernetes + Argo + RabbitMQ + Observability

Este projeto é um laboratório local para estudo de SRE/DevOps utilizando Kubernetes (Kind), Argo Workflows, RabbitMQ e observabilidade.

O objetivo é simular um fluxo real de plataforma com:
- Deploy de aplicações via Helm
- Jobs e Deployments no Kubernetes
- Workflows com Argo
- Mensageria com RabbitMQ
- Observabilidade com Datadog (opcional)

---

# 🧱 Stack do Lab

- Kubernetes (Kind)
- Ingress NGINX
- Argo Workflows
- RabbitMQ
- Python Producer/Consumer
- Datadog (opcional)

---

# 📁 Estrutura do projeto

```text
helm/
  ingress-nginx/
  messaging-lab/
  argo/

apps/
  producer/
  consumer/

workflows/
  producer-workflow.yaml

kind/
  kind-config.yaml

