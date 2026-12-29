import { Container, Title, Text, Button } from "@mantine/core";

export default function App() {
  return (
    <Container py="xl">
      <Title order={1}>noclegPlus</Title>
      <Text mt="sm" c="dimmed">
        Szkielet frontendu (React + Vite + Mantine) działa poprawnie.
      </Text>
      <Button mt="md">Testowy przycisk Mantine</Button>
    </Container>
  );
}
