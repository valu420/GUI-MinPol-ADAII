%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Proyecto_Gurobi.mzn
% Modelo MinPol - Versión MILP compatible con Gurobi
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

int: n;                % número total de personas
int: m;                % número de opiniones

set of int: OPINIONES = 1..m;
set of int: RESIST = 1..3;

array[OPINIONES] of int: p;              % personas por opinión inicial
array[OPINIONES, RESIST] of int: s;      % personas por opinión y resistencia
array[OPINIONES] of int: v;              % valores de opinión (escalados)

float: ct;             % costo máximo permitido
float: maxMovs;        % máximo de movimientos permitidos

array[RESIST] of float: alpha = [1.0, 1.5, 2.0];

array[RESIST, OPINIONES, OPINIONES] of var int: x;

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Restricciones de dominio y disponibilidad
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

constraint
forall(k in RESIST, i in OPINIONES, j in OPINIONES)(
    x[k,i,j] >= 0
);

constraint
forall(i in OPINIONES, k in RESIST)(
    sum(j in OPINIONES)(x[k,i,j]) <= s[i,k]
);

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Distribución final
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

array[OPINIONES] of var int: p_final;

constraint
forall(i in OPINIONES)(
    p_final[i] = sum(k in RESIST, j in OPINIONES)(x[k,j,i])
);

constraint
sum(i in OPINIONES)(p_final[i]) = n;

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Restricciones de costo y movimientos
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

constraint
sum(k in RESIST, i in OPINIONES, j in OPINIONES)(
    x[k,i,j] * abs(i - j) * alpha[k]
) <= ct;

constraint
sum(k in RESIST, i in OPINIONES, j in OPINIONES)(
    x[k,i,j] * abs(i - j)
) <= maxMovs;

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Mediana (linealizada con variables binarias)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

array[OPINIONES] of var 0..1: y;

constraint
sum(i in OPINIONES)(y[i]) = 1;

constraint
forall(i in OPINIONES)(
    sum(j in OPINIONES where j <= i)(p_final[j]) >= ((n + 1) div 2) * y[i]
);

constraint
forall(i in OPINIONES)(
    sum(j in OPINIONES where j >= i)(p_final[j]) >= ((n + 1) div 2) * y[i]
);

var int: med_val;
constraint
med_val = sum(i in OPINIONES)(v[i] * y[i]);

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Distancias absolutas (linealizadas)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

array[OPINIONES] of var int: d;

constraint
forall(i in OPINIONES)(
    d[i] >=  v[i] - med_val /\
    d[i] >= -v[i] + med_val
);

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Función objetivo
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

var int: polarization;

constraint
polarization = sum(i in OPINIONES)(p_final[i] * d[i]);

solve minimize polarization;

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Salida completa (igual a la versión con Gecode)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

output [
  show(polarization), "\n",
  "1\n",
  concat([
    show(x[1,i,j]) ++ if j < m then "," else "\n" endif
    | i in OPINIONES, j in OPINIONES
  ]),
  "2\n",
  concat([
    show(x[2,i,j]) ++ if j < m then "," else "\n" endif
    | i in OPINIONES, j in OPINIONES
  ]),
  "3\n",
  concat([
    show(x[3,i,j]) ++ if j < m then "," else "\n" endif
    | i in OPINIONES, j in OPINIONES
  ])
];