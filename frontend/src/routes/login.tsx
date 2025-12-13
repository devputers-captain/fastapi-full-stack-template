import { Button } from "@/components/ui/button"
import { useAuth } from "@/hooks/useAuth"
import { useCustomToast } from "@/hooks/useCustomToast"
import { Box, Container, Heading, Input, Stack, Text, VStack } from "@chakra-ui/react"
import { createFileRoute, useNavigate } from "@tanstack/react-router"
import { useState } from "react"

export const Route = createFileRoute("/login")({
  component: LoginPage,
})

function LoginPage() {
  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")
  const [isLoading, setIsLoading] = useState(false)
  const { login } = useAuth()
  const navigate = useNavigate()
  const { showError, showSuccess } = useCustomToast()

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setIsLoading(true)

    try {
      await login(email, password)
      showSuccess("Login successful")
      navigate({ to: "/" })
    } catch (error) {
      showError("Login failed", "Please check your credentials and try again")
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <Container maxW="md" py={12}>
      <VStack gap={8}>
        <VStack gap={2}>
          <Heading size="xl">Welcome Back</Heading>
          <Text color="gray.600">Sign in to your account</Text>
        </VStack>

        <Box as="form" onSubmit={handleSubmit} w="100%">
          <Stack gap={4}>
            <VStack gap={2} align="start">
              <Text fontWeight="medium">Email</Text>
              <Input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="your@email.com"
                required
              />
            </VStack>

            <VStack gap={2} align="start">
              <Text fontWeight="medium">Password</Text>
              <Input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="••••••••"
                required
              />
            </VStack>

            <Button type="submit" w="100%" loading={isLoading}>
              Sign In
            </Button>
          </Stack>
        </Box>

        <Text fontSize="sm" color="gray.600">
          Don't have an account?{" "}
          <Text as="span" color="blue.500" cursor="pointer" onClick={() => navigate({ to: "/signup" })}>
            Sign up
          </Text>
        </Text>
      </VStack>
    </Container>
  )
}
