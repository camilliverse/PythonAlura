// Exemplo ilustrativo em Node.js
const express = require('express');
const app = express();

// Middleware simples de logging
app.use((req, res, next) => {
  const start = process.hrtime();
  res.on('finish', () => {
    const diff = process.hrtime(start);
    const elapsed = diff[0] * 1e3 + diff[1] / 1e6; // tempo em milissegundos
    console.log(`[*] ${req.method} ${req.url} - ${elapsed.toFixed(2)}ms`);
  });
  next();
});

// Rotas e demais configurações

app.listen(3000, () => console.log('Servidor rodando na porta 3000'));

//Imagine um cenário em que uma API de autenticação apresenta um
//  aumento súbito no tempo de resposta. Com um sistema de observabilidade 
// bem estruturado, o techlead pode reunir métricas que mostram a elevação desses tempos, 
// correlacionar com um aumento na quantidade de requisições ou identificar um erro em um serviço subjacente através dos 
// logs. Um exemplo simples em pseudo-código para coleta de métricas seria:


